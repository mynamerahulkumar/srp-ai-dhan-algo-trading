"""1-hour EMA 9/21 crossover strategy for NSE/BSE cash stocks.

Fetches historical 1-hour candles from DhanHQ, replays long-only paper trades,
prints the latest signal, writes signals and PnL to CSV, and can place a
confirmed live order for the latest actionable signal.

Default execution is PAPER. Live orders require TRADE_MODE=LIVE and typed
confirmation. Historical replay never sends live orders.
"""

from __future__ import annotations

import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from dhanhq import DhanContext, dhanhq

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
IST = timezone(timedelta(hours=5, minutes=30))
INSTRUMENT_TYPE = "EQUITY"
INTERVAL_MINUTES = 60
NOTIONAL_WARN_LIMIT = 50_000.0
CHUNK_DAYS = 5
DATA_API_PAUSE_SECONDS = 0.25

AUTH_ERROR_CODES = {"DH-901", "807", "808", "809", "810"}
DATA_PLAN_ERROR_CODES = {"DH-902", "806"}
INVALID_INSTRUMENT_CODES = {"813"}

EXCHANGE_SEGMENTS = {
    "NSE": dhanhq.NSE,
    "BSE": dhanhq.BSE,
}
PRODUCT_TYPES = {
    "CNC": dhanhq.CNC,
    "INTRADAY": dhanhq.INTRA,
    "INTRA": dhanhq.INTRA,
    "MARGIN": dhanhq.MARGIN,
    "MTF": dhanhq.MTF,
}
ORDER_TYPES = {
    "LIMIT": dhanhq.LIMIT,
    "MARKET": dhanhq.MARKET,
}


def format_sdk_error(remarks: Any) -> str:
    """Turn SDK remarks into a readable error string."""
    if isinstance(remarks, dict):
        error_code = str(remarks.get("error_code") or remarks.get("errorCode") or "")
        error_type = remarks.get("error_type") or remarks.get("errorType") or ""
        error_message = (
            remarks.get("error_message")
            or remarks.get("errorMessage")
            or remarks.get("message")
            or ""
        )
        parts = [part for part in (error_code, error_type, error_message) if part]
        detail = " | ".join(str(part) for part in parts) or str(remarks)

        if error_code in AUTH_ERROR_CODES:
            return (
                f"{detail}. Check DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN, "
                "then generate a fresh access token if needed."
            )
        if error_code in DATA_PLAN_ERROR_CODES:
            return (
                f"{detail}. Historical data requires an active Dhan Data API plan. "
                "Open web.dhan.co -> My Profile -> Access DhanHQ APIs and confirm dataPlan."
            )
        if error_code in INVALID_INSTRUMENT_CODES:
            return f"{detail}. The resolved security ID was rejected by Dhan."
        return detail

    return str(remarks) if remarks else "Unknown Dhan API error"


def require_success(response: dict[str, Any], action: str) -> Any:
    """Return SDK payload data or raise a readable API error."""
    if not isinstance(response, dict):
        raise RuntimeError(f"{action} failed: unexpected SDK response {response!r}")

    if response.get("status") != "success":
        remarks = format_sdk_error(response.get("remarks"))
        raise RuntimeError(f"{action} failed: {remarks}")

    data = response.get("data")
    if data in (None, "", []):
        raise RuntimeError(f"{action} failed: Dhan returned an empty payload.")
    return data


def env_str(name: str, default: str = "") -> str:
    """Read a stripped environment value."""
    return os.getenv(name, default).strip()


def env_int(name: str, default: int) -> int:
    """Read a positive integer environment value."""
    raw = env_str(name)
    if not raw:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise SystemExit(f"{name} must be an integer, got {raw!r}.") from exc
    if value <= 0:
        raise SystemExit(f"{name} must be greater than 0.")
    return value


def load_config() -> dict[str, Any]:
    """Load credentials and strategy settings from the project-root .env file."""
    load_dotenv(PROJECT_ROOT / ".env", override=True)

    client_id = env_str("DHAN_CLIENT_ID")
    access_token = env_str("DHAN_ACCESS_TOKEN")
    if (
        not client_id
        or not access_token
        or client_id == "your_client_id"
        or access_token == "your_access_token"
    ):
        raise SystemExit(
            "Missing credentials. Set DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN in the .env file."
        )

    symbol = env_str("SYMBOL", "RELIANCE").upper()
    exchange = env_str("EXCHANGE", "NSE").upper()
    trade_mode = env_str("TRADE_MODE", "PAPER").upper()
    product_key = env_str("PRODUCT_TYPE", "CNC").upper()
    order_key = env_str("ORDER_TYPE", "LIMIT").upper()
    ema_fast = env_int("EMA_FAST", 9)
    ema_slow = env_int("EMA_SLOW", 21)

    if exchange not in EXCHANGE_SEGMENTS:
        raise SystemExit("EXCHANGE must be NSE or BSE.")
    if trade_mode not in {"PAPER", "LIVE"}:
        raise SystemExit("TRADE_MODE must be PAPER or LIVE.")
    if product_key not in PRODUCT_TYPES:
        raise SystemExit("PRODUCT_TYPE must be CNC, INTRADAY, MARGIN, or MTF.")
    if order_key not in ORDER_TYPES:
        raise SystemExit("ORDER_TYPE must be LIMIT or MARKET.")
    if ema_fast >= ema_slow:
        raise SystemExit("EMA_FAST must be smaller than EMA_SLOW.")

    return {
        "client_id": client_id,
        "access_token": access_token,
        "symbol": symbol,
        "exchange": exchange,
        "exchange_segment": EXCHANGE_SEGMENTS[exchange],
        "quantity": env_int("QUANTITY", 1),
        "trade_mode": trade_mode,
        "product_type": PRODUCT_TYPES[product_key],
        "order_type": ORDER_TYPES[order_key],
        "lookback_days": env_int("LOOKBACK_DAYS", 90),
        "ema_fast": ema_fast,
        "ema_slow": ema_slow,
    }


def create_client(config: dict[str, Any]) -> dhanhq:
    """Initialize the DhanHQ SDK client."""
    try:
        context = DhanContext(config["client_id"], config["access_token"])
        return dhanhq(context)
    except Exception as exc:
        raise SystemExit(f"Unable to initialize the DhanHQ client: {exc}") from exc


def resolve_security_id(config: dict[str, Any]) -> str:
    """Resolve the cash-market security ID from the Dhan security master."""
    try:
        security_master = dhanhq.fetch_security_list("compact")
    except Exception as exc:
        raise SystemExit(f"Unable to download the Dhan security master: {exc}") from exc

    if security_master is None or security_master.empty:
        raise SystemExit("Unable to fetch the Dhan security master.")

    required_columns = {
        "SEM_EXM_EXCH_ID",
        "SEM_INSTRUMENT_NAME",
        "SEM_TRADING_SYMBOL",
        "SEM_SMST_SECURITY_ID",
    }
    missing = required_columns.difference(security_master.columns)
    if missing:
        raise SystemExit(
            "Security master is missing expected columns: " + ", ".join(sorted(missing))
        )

    match = security_master[
        (security_master["SEM_EXM_EXCH_ID"].astype(str).str.upper() == config["exchange"])
        & (security_master["SEM_INSTRUMENT_NAME"].astype(str).str.upper() == INSTRUMENT_TYPE)
        & (security_master["SEM_TRADING_SYMBOL"].astype(str).str.upper() == config["symbol"])
    ]
    if match.empty:
        raise SystemExit(
            f"No {config['exchange']} equity match found for {config['symbol']} "
            "in the security master."
        )

    security_id = str(match.iloc[0]["SEM_SMST_SECURITY_ID"]).strip()
    if not security_id or security_id.lower() == "nan":
        raise SystemExit(f"Resolved an invalid security ID for {config['symbol']}.")
    return security_id


def candles_to_frame(dhan: dhanhq, candles: dict[str, Any]) -> pd.DataFrame:
    """Convert a Dhan candle payload into a sorted OHLC DataFrame."""
    required_fields = ("timestamp", "open", "high", "low", "close", "volume")
    missing = [field for field in required_fields if field not in candles]
    if missing:
        raise RuntimeError("Hourly candle data is missing fields: " + ", ".join(missing))

    try:
        timestamps = [dhan.convert_to_date_time(ts) for ts in candles["timestamp"]]
    except Exception as exc:
        raise RuntimeError(f"Unable to convert historical timestamps: {exc}") from exc

    frame = pd.DataFrame(
        {
            "DateTime": timestamps,
            "Open": candles["open"],
            "High": candles["high"],
            "Low": candles["low"],
            "Close": candles["close"],
            "Volume": candles["volume"],
        }
    )
    if frame.empty:
        raise RuntimeError("Hourly candle data returned no candles.")

    frame["DateTime"] = pd.to_datetime(frame["DateTime"])
    if frame["DateTime"].dt.tz is None:
        frame["DateTime"] = frame["DateTime"].dt.tz_localize(IST)
    else:
        frame["DateTime"] = frame["DateTime"].dt.tz_convert(IST)

    numeric_columns = ("Open", "High", "Low", "Close", "Volume")
    for column in numeric_columns:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    frame = frame.dropna(subset=["DateTime", "Open", "High", "Low", "Close"])
    frame = frame.sort_values("DateTime").drop_duplicates("DateTime").reset_index(drop=True)
    return frame


def request_hourly_chunk(
    dhan: dhanhq,
    config: dict[str, Any],
    security_id: str,
    from_dt: datetime,
    to_dt: datetime,
) -> pd.DataFrame:
    """Fetch one 1-hour candle window from Dhan."""
    from_date = from_dt.strftime("%Y-%m-%d %H:%M:%S")
    to_date = to_dt.strftime("%Y-%m-%d %H:%M:%S")
    try:
        response = dhan.intraday_minute_data(
            security_id=security_id,
            exchange_segment=config["exchange_segment"],
            instrument_type=INSTRUMENT_TYPE,
            from_date=from_date,
            to_date=to_date,
            interval=INTERVAL_MINUTES,
            oi=False,
        )
    except Exception as exc:
        raise RuntimeError(f"Hourly historical data request failed: {exc}") from exc

    candles = require_success(response, "Hourly historical data")
    if not isinstance(candles, dict):
        raise RuntimeError("Hourly historical data failed: unexpected candle payload.")
    return candles_to_frame(dhan, candles)


def fetch_hourly_ohlc(
    dhan: dhanhq, config: dict[str, Any], security_id: str
) -> pd.DataFrame:
    """Fetch 1-hour candles, falling back to smaller date chunks if needed."""
    now = datetime.now(IST)
    start = now - timedelta(days=config["lookback_days"])

    try:
        frame = request_hourly_chunk(dhan, config, security_id, start, now)
        if not frame.empty:
            return drop_incomplete_candle(frame)
    except RuntimeError as exc:
        print(f"Full lookback fetch failed ({exc}). Retrying in {CHUNK_DAYS}-day chunks.")

    frames: list[pd.DataFrame] = []
    chunk_start = start
    while chunk_start < now:
        chunk_end = min(chunk_start + timedelta(days=CHUNK_DAYS), now)
        try:
            chunk = request_hourly_chunk(dhan, config, security_id, chunk_start, chunk_end)
            if not chunk.empty:
                frames.append(chunk)
        except RuntimeError as exc:
            print(
                "Skipping hourly chunk "
                f"{chunk_start:%Y-%m-%d} to {chunk_end:%Y-%m-%d}: {exc}"
            )
        chunk_start = chunk_end
        time.sleep(DATA_API_PAUSE_SECONDS)

    if not frames:
        raise SystemExit("Unable to fetch 1-hour historical candles from Dhan.")

    frame = (
        pd.concat(frames, ignore_index=True)
        .sort_values("DateTime")
        .drop_duplicates("DateTime")
        .reset_index(drop=True)
    )
    return drop_incomplete_candle(frame)


def drop_incomplete_candle(df: pd.DataFrame) -> pd.DataFrame:
    """Drop the current unfinished hourly candle so signals use closed bars."""
    if df.empty:
        return df

    now = datetime.now(IST)
    last = df["DateTime"].iloc[-1].to_pydatetime()
    session_end = last.replace(hour=15, minute=30, second=0, microsecond=0)
    candle_end = last + timedelta(minutes=INTERVAL_MINUTES)
    complete_at = min(candle_end, session_end) if last.date() == session_end.date() else candle_end
    if now < complete_at:
        df = df.iloc[:-1].reset_index(drop=True)
    if df.empty:
        raise SystemExit("No completed 1-hour candles are available yet.")
    return df


def add_emas(df: pd.DataFrame, ema_fast: int, ema_slow: int) -> pd.DataFrame:
    """Add EMA columns computed from Close."""
    result = df.copy()
    result["EMA_FAST"] = result["Close"].ewm(span=ema_fast, adjust=False).mean()
    result["EMA_SLOW"] = result["Close"].ewm(span=ema_slow, adjust=False).mean()
    return result


def add_signals(df: pd.DataFrame) -> pd.DataFrame:
    """Mark BUY/SELL/HOLD from EMA crossovers."""
    result = df.copy()
    prev_fast = result["EMA_FAST"].shift(1)
    prev_slow = result["EMA_SLOW"].shift(1)
    buy = (prev_fast <= prev_slow) & (result["EMA_FAST"] > result["EMA_SLOW"])
    sell = (prev_fast >= prev_slow) & (result["EMA_FAST"] < result["EMA_SLOW"])
    result["Signal"] = "HOLD"
    result.loc[buy, "Signal"] = "BUY"
    result.loc[sell, "Signal"] = "SELL"
    result.loc[result.index[0], "Signal"] = "HOLD"
    return result


def replay_long_only(df: pd.DataFrame, quantity: int) -> tuple[pd.DataFrame, dict[str, Any]]:
    """Replay historical crossovers as long-only paper trades."""
    result = df.copy()
    actions: list[str] = []
    fill_prices: list[float | None] = []
    positions: list[str] = []
    trade_pnls: list[float] = []
    cumulative_pnls: list[float] = []

    position = "FLAT"
    entry_price: float | None = None
    cumulative = 0.0
    closed_trades = 0
    winning_trades = 0

    for row in result.itertuples(index=False):
        action = "NONE"
        fill_price: float | None = None
        trade_pnl = 0.0
        close = float(row.Close)

        if row.Signal == "BUY" and position == "FLAT":
            action = "BUY"
            fill_price = close
            position = "LONG"
            entry_price = close
        elif row.Signal == "SELL" and position == "LONG" and entry_price is not None:
            action = "SELL"
            fill_price = close
            trade_pnl = (close - entry_price) * quantity
            cumulative += trade_pnl
            closed_trades += 1
            if trade_pnl > 0:
                winning_trades += 1
            position = "FLAT"
            entry_price = None

        actions.append(action)
        fill_prices.append(fill_price)
        positions.append(position)
        trade_pnls.append(trade_pnl)
        cumulative_pnls.append(cumulative)

    result["Action"] = actions
    result["FillPrice"] = fill_prices
    result["Position"] = positions
    result["TradePnL"] = trade_pnls
    result["CumulativePnL"] = cumulative_pnls

    last_close = float(result["Close"].iloc[-1])
    unrealized = 0.0
    if position == "LONG" and entry_price is not None:
        unrealized = (last_close - entry_price) * quantity

    summary = {
        "position": position,
        "entry_price": entry_price,
        "closed_trades": closed_trades,
        "winning_trades": winning_trades,
        "realized_pnl": cumulative,
        "unrealized_pnl": unrealized,
        "total_pnl": cumulative + unrealized,
        "latest_action": actions[-1],
        "latest_signal": str(result["Signal"].iloc[-1]),
    }
    return result, summary


def csv_path(symbol: str) -> Path:
    """Return the output CSV path for the selected symbol."""
    return SCRIPT_DIR / f"{symbol.lower()}_ema_crossover_1h.csv"


def save_csv(df: pd.DataFrame, config: dict[str, Any]) -> Path:
    """Write candles, signals, paper actions, and PnL to CSV."""
    export = pd.DataFrame(
        {
            "DateTime": df["DateTime"].dt.strftime("%Y-%m-%d %H:%M:%S"),
            "Open": df["Open"],
            "High": df["High"],
            "Low": df["Low"],
            "Close": df["Close"],
            "Volume": df["Volume"],
            f"EMA {config['ema_fast']}": df["EMA_FAST"],
            f"EMA {config['ema_slow']}": df["EMA_SLOW"],
            "Signal": df["Signal"],
            "Action": df["Action"],
            "FillPrice": df["FillPrice"],
            "Position": df["Position"],
            "TradePnL": df["TradePnL"],
            "CumulativePnL": df["CumulativePnL"],
        }
    )
    path = csv_path(config["symbol"])
    export.to_csv(path, index=False)
    return path


def display_summary(
    df: pd.DataFrame,
    config: dict[str, Any],
    security_id: str,
    summary: dict[str, Any],
    csv_file: Path,
) -> None:
    """Print the latest signal, EMA values, and PnL summary."""
    latest = df.iloc[-1]
    print()
    print(f"Symbol: {config['symbol']}")
    print(f"Security ID: {security_id}")
    print(f"Exchange: {config['exchange_segment']}")
    print("Timeframe: 1 hour")
    print(f"Latest candle: {latest['DateTime']}")
    print(f"Close: {float(latest['Close']):,.2f}")
    print(f"EMA {config['ema_fast']}: {float(latest['EMA_FAST']):,.2f}")
    print(f"EMA {config['ema_slow']}: {float(latest['EMA_SLOW']):,.2f}")
    print(f"Signal: {summary['latest_signal']}")
    print(f"Latest action: {summary['latest_action']}")
    print(f"Position: {summary['position']}")
    print(f"Quantity: {config['quantity']}")
    print(f"Trade mode: {config['trade_mode']}")
    print(f"Closed trades: {summary['closed_trades']}")
    print(f"Winning trades: {summary['winning_trades']}")
    print(f"Realized PnL: {summary['realized_pnl']:,.2f}")
    print(f"Unrealized PnL: {summary['unrealized_pnl']:,.2f}")
    print(f"Total PnL: {summary['total_pnl']:,.2f}")
    print(f"Saved signals and PnL to {csv_file}")


def preview_order(
    config: dict[str, Any],
    security_id: str,
    action: str,
    price: float,
) -> float:
    """Print a readable order preview and return notional value."""
    notional = price * config["quantity"]
    print()
    print("Order preview")
    print(f"  Mode: {config['trade_mode']}")
    print(f"  Symbol: {config['symbol']}")
    print(f"  Security ID: {security_id}")
    print(f"  Exchange: {config['exchange_segment']}")
    print(f"  Side: {action}")
    print(f"  Quantity: {config['quantity']}")
    print(f"  Order type: {config['order_type']}")
    print(f"  Product type: {config['product_type']}")
    print(f"  Price: {price:,.2f}")
    print(f"  Notional: Rs. {notional:,.2f}")
    if notional > NOTIONAL_WARN_LIMIT:
        print(f"  Warning: notional exceeds Rs. {NOTIONAL_WARN_LIMIT:,.0f}.")
    return notional


def place_paper_order(action: str, price: float, quantity: int) -> None:
    """Record a simulated order without calling Dhan trading APIs."""
    paper_id = f"PAPER-{datetime.now(IST):%Y%m%d%H%M%S}"
    print()
    print("Paper trade recorded. No live order was sent.")
    print(f"  Paper order ID: {paper_id}")
    print(f"  Side: {action}")
    print(f"  Quantity: {quantity}")
    print(f"  Fill price: {price:,.2f}")


def confirm_live_order() -> bool:
    """Require typed confirmation before a live order."""
    if not sys.stdin.isatty():
        print("Live order skipped: confirmation requires an interactive terminal.")
        return False
    answer = input("Type YES to place this live order: ").strip()
    return answer == "YES"


def place_live_order(
    dhan: dhanhq,
    config: dict[str, Any],
    security_id: str,
    action: str,
    price: float,
) -> None:
    """Place a confirmed live Dhan order for the latest actionable signal."""
    transaction_type = dhanhq.BUY if action == "BUY" else dhanhq.SELL
    order_price = 0.0 if config["order_type"] == dhanhq.MARKET else float(price)
    try:
        response = dhan.place_order(
            security_id=security_id,
            exchange_segment=config["exchange_segment"],
            transaction_type=transaction_type,
            quantity=config["quantity"],
            order_type=config["order_type"],
            product_type=config["product_type"],
            price=order_price,
            validity=dhanhq.DAY,
            tag="ema_cross_1h",
        )
        data = require_success(response, "Live order placement")
    except Exception as exc:
        raise SystemExit(f"Live order was not placed: {exc}") from exc

    order_id = ""
    order_status = ""
    if isinstance(data, dict):
        order_id = str(data.get("orderId") or data.get("order_id") or "")
        order_status = str(data.get("orderStatus") or data.get("order_status") or "")
    print()
    print("Live order submitted.")
    if order_id:
        print(f"  Order ID: {order_id}")
    if order_status:
        print(f"  Status: {order_status}")


def act_on_latest_signal(
    dhan: dhanhq,
    df: pd.DataFrame,
    config: dict[str, Any],
    security_id: str,
    summary: dict[str, Any],
) -> None:
    """Paper-trade or optionally live-trade only the latest closed-bar action."""
    action = summary["latest_action"]
    if action not in {"BUY", "SELL"}:
        print()
        print("No new order: the latest closed candle is not an actionable entry or exit.")
        return

    price = float(df["Close"].iloc[-1])
    preview_order(config, security_id, action, price)

    if config["trade_mode"] == "PAPER":
        place_paper_order(action, price, config["quantity"])
        return

    print("LIVE mode is enabled. Historical replay stayed simulated.")
    if not confirm_live_order():
        print("Live order cancelled.")
        return
    place_live_order(dhan, config, security_id, action, price)


def main() -> None:
    config = load_config()
    dhan = create_client(config)
    security_id = resolve_security_id(config)
    print(f"Resolved {config['symbol']} security ID: {security_id}")

    ohlc = fetch_hourly_ohlc(dhan, config, security_id)
    min_bars = config["ema_slow"] + 1
    if len(ohlc) < min_bars:
        raise SystemExit(
            f"Need at least {min_bars} completed 1-hour candles, got {len(ohlc)}."
        )

    with_emas = add_emas(ohlc, config["ema_fast"], config["ema_slow"])
    with_signals = add_signals(with_emas)
    replayed, summary = replay_long_only(with_signals, config["quantity"])
    csv_file = save_csv(replayed, config)
    display_summary(replayed, config, security_id, summary, csv_file)
    act_on_latest_signal(dhan, replayed, config, security_id, summary)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("Interrupted.")
