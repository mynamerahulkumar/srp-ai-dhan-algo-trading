"""Fetch RELIANCE daily OHLC from DhanHQ, compute EMA 9/21, and export CSV.

This script is data-only. It does not place, modify, or cancel orders.
"""

from __future__ import annotations

import os
import sys
from datetime import datetime, timedelta
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from dhanhq import DhanContext, dhanhq

SYMBOL = "RELIANCE"
EXCHANGE = "NSE"
INSTRUMENT_TYPE = "EQUITY"
LOOKBACK_DAYS = 180
DISPLAY_ROWS = 10
CSV_PATH = "reliance_daily_ohlc_ema.csv"

AUTH_ERROR_CODES = {"DH-901", "807", "808", "809", "810"}
DATA_PLAN_ERROR_CODES = {"DH-902", "806"}
INVALID_INSTRUMENT_CODES = {"813"}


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
    """Return SDK payload data or exit with a readable API error."""
    if not isinstance(response, dict):
        raise SystemExit(f"{action} failed: unexpected SDK response {response!r}")

    if response.get("status") != "success":
        remarks = format_sdk_error(response.get("remarks"))
        raise SystemExit(f"{action} failed: {remarks}")

    data = response.get("data")
    if data in (None, "", []):
        raise SystemExit(f"{action} failed: Dhan returned an empty payload.")
    return data


def load_credentials() -> tuple[str, str]:
    """Read Dhan credentials from the environment after loading .env."""
    load_dotenv()
    client_id = os.getenv("DHAN_CLIENT_ID", "").strip()
    access_token = os.getenv("DHAN_ACCESS_TOKEN", "").strip()

    if not client_id or not access_token:
        raise SystemExit(
            "Missing credentials. Set DHAN_CLIENT_ID and DHAN_ACCESS_TOKEN in the .env file."
        )
    return client_id, access_token


def create_client() -> dhanhq:
    """Initialize the DhanHQ SDK client."""
    client_id, access_token = load_credentials()
    try:
        context = DhanContext(client_id, access_token)
        return dhanhq(context)
    except Exception as exc:
        raise SystemExit(f"Unable to initialize the DhanHQ client: {exc}") from exc


def resolve_reliance_security_id() -> str:
    """Resolve RELIANCE NSE equity security ID from the Dhan security master."""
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
        (security_master["SEM_EXM_EXCH_ID"].astype(str).str.upper() == EXCHANGE)
        & (security_master["SEM_INSTRUMENT_NAME"].astype(str).str.upper() == INSTRUMENT_TYPE)
        & (security_master["SEM_TRADING_SYMBOL"].astype(str).str.upper() == SYMBOL)
    ]

    if match.empty:
        raise SystemExit(f"No NSE equity match found for {SYMBOL} in the security master.")

    security_id = str(match.iloc[0]["SEM_SMST_SECURITY_ID"]).strip()
    if not security_id or security_id.lower() == "nan":
        raise SystemExit(f"Resolved an invalid security ID for {SYMBOL}.")
    return security_id


def fetch_daily_ohlc(dhan: dhanhq, security_id: str) -> pd.DataFrame:
    """Fetch historical daily candles and convert them into a DataFrame."""
    to_date = datetime.now().strftime("%Y-%m-%d")
    from_date = (datetime.now() - timedelta(days=LOOKBACK_DAYS)).strftime("%Y-%m-%d")

    try:
        response = dhan.historical_daily_data(
            security_id=security_id,
            exchange_segment=dhanhq.NSE,
            instrument_type=INSTRUMENT_TYPE,
            from_date=from_date,
            to_date=to_date,
        )
    except Exception as exc:
        raise SystemExit(f"Historical daily data request failed: {exc}") from exc

    candles = require_success(response, "Historical daily data")
    if not isinstance(candles, dict):
        raise SystemExit("Historical daily data failed: unexpected candle payload.")

    required_fields = ("timestamp", "open", "high", "low", "close", "volume")
    missing = [field for field in required_fields if field not in candles]
    if missing:
        raise SystemExit(
            "Historical daily data is missing fields: " + ", ".join(missing)
        )

    try:
        timestamps = [dhan.convert_to_date_time(ts) for ts in candles["timestamp"]]
    except Exception as exc:
        raise SystemExit(f"Unable to convert historical timestamps: {exc}") from exc

    df = pd.DataFrame(
        {
            "Date": timestamps,
            "Open": candles["open"],
            "High": candles["high"],
            "Low": candles["low"],
            "Close": candles["close"],
            "Volume": candles["volume"],
        }
    )
    if df.empty:
        raise SystemExit("Historical daily data returned no candles.")

    df["Date"] = pd.to_datetime(df["Date"]).dt.date
    df = df.sort_values("Date").reset_index(drop=True)
    return df


def add_emas(df: pd.DataFrame) -> pd.DataFrame:
    """Add EMA 9 and EMA 21 columns computed from Close."""
    result = df.copy()
    result["EMA 9"] = result["Close"].ewm(span=9, adjust=False).mean()
    result["EMA 21"] = result["Close"].ewm(span=21, adjust=False).mean()
    return result


def display_latest(df: pd.DataFrame, security_id: str) -> None:
    """Print the latest daily records with EMA values."""
    latest = df.tail(DISPLAY_ROWS).copy()
    latest["Date"] = latest["Date"].astype(str)
    for column in ("Open", "High", "Low", "Close", "EMA 9", "EMA 21"):
        latest[column] = latest[column].map(lambda value: f"{value:,.2f}")
    latest["Volume"] = latest["Volume"].map(lambda value: f"{int(value):,}")

    print(f"Symbol: {SYMBOL}")
    print(f"Security ID: {security_id}")
    print(f"Exchange: {dhanhq.NSE}")
    print(f"Latest {min(DISPLAY_ROWS, len(df))} daily records:\n")
    print(latest.to_string(index=False))


def save_csv(df: pd.DataFrame) -> None:
    """Write the full OHLC + EMA series to CSV."""
    export = df.copy()
    export["Date"] = export["Date"].astype(str)
    export.to_csv(CSV_PATH, index=False)
    print(f"\nSaved {len(export)} rows to {CSV_PATH}")


def main() -> None:
    dhan = create_client()
    security_id = resolve_reliance_security_id()
    print(f"Resolved {SYMBOL} security ID: {security_id}")

    ohlc = fetch_daily_ohlc(dhan, security_id)
    result = add_emas(ohlc)
    display_latest(result, security_id)
    save_csv(result)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("Interrupted.")
