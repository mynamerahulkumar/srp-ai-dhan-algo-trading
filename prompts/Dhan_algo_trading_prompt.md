# SRP AI – 15 DhanHQ Strategy-Specific Cursor Prompts

## How to use

1. Keep the shared master specification at `prompts/Dhan_common_prompt.md`.
2. For each strategy, create a separate Cursor project/repository using the exact repository name shown below.
3. Paste only that strategy's prompt into Cursor.
4. Cursor must first read `prompts/Dhan_common_prompt.md` completely and follow it as the mandatory common specification. Do not copy or reinterpret the common requirements selectively.
5. Provide the strategy prompt as the strategy-specific specification. If the common file is not present in the new project, add it at exactly `prompts/Dhan_common_prompt.md` before asking Cursor to code.
6. The repository URL below assumes the GitHub username `mynamerahulkumar`. Change the owner only if your actual GitHub username differs.

IMPORTANT:
- The common prompt and the strategy prompt must be followed together.
- The strategy prompt defines the strategy's instruments and trading rules; the common prompt defines shared engineering, risk, safety and documentation requirements.
- Do not invent DhanHQ API capabilities, market data, option Greeks, historical option prices or backtest results.
- Exactly four deliverable application files are required by the common prompt: `main.py`, `.env`, `requirements.txt`, `README.md`. The common prompt itself is an input specification at `prompts/Dhan_common_prompt.md`, not an additional application deliverable.
- Use PAPER mode by default. Never enable live trading automatically.

---

# 01. EMA Crossover

**GitHub repository:** `01srp-ai-ema-crossover`  
**GitHub URL:** https://github.com/mynamerahulkumar/01srp-ai-ema-crossover

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity trading application using an EMA Crossover strategy.

INSTRUMENTS AND CONFIGURATION
- Trade NSE equity stocks only. No options, futures or crypto.
- Read the stock universe from `.env`: support a comma-separated STOCK_WATCHLIST and optionally a verified NIFTY50/NIFTY100 universe selector. Default to manual/custom selection.
- Make timeframe, EMA periods, ATR period, stop-loss multiplier, target R multiple, trailing-stop activation, maximum holding candles, trading hours, capital, risk and position limits configurable.
- Defaults: 5-minute candles; EMA 9, 21 and 50; ATR 14; stop 1.5 ATR; target 2R; begin optional trailing after 1R; maximum hold 12 completed candles; exit by 15:15 IST.

SIGNALS
- Long entry only when EMA9 crosses above EMA21 on a completed candle and close is above EMA50.
- Exit on the opposite EMA9/EMA21 cross, stop-loss, target, maximum holding period or mandatory end-of-day exit.
- Do not add short selling unless separately requested in this strategy file.

IMPLEMENTATION
- Read and follow `prompts/Dhan_common_prompt.md` in full before coding. Treat it as mandatory shared requirements.
- Implement exactly the four deliverable files required by the common prompt: `main.py`, `.env`, `requirements.txt`, `README.md`.
- Resolve symbols/security IDs from verified current Dhan instrument data; never hardcode them.
- Keep all strategy and instrument settings configurable in `.env`.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE modes, with all common risk, cost, logging, recovery and broker-safety requirements.
- README must include this complete strategy prompt and the common prompt content or a clear complete copy of it, plus formulas, examples and operating instructions.
- Do not claim backtest or live validation unless actually performed.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 02. RSI Momentum

**GitHub repository:** `02srp-ai-rsi-momentum`  
**GitHub URL:** https://github.com/mynamerahulkumar/02srp-ai-rsi-momentum

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity trading application using an RSI Momentum strategy.

INSTRUMENTS AND CONFIGURATION
- Trade NSE equity stocks only. No options, futures or crypto.
- Configure STOCK_WATCHLIST and optional verified NIFTY50 universe selection in `.env`; manual selection is the default.
- Defaults: 5-minute candles; RSI14; EMA50; ADX14; ATR14; Volume SMA20; RSI entry threshold 55; RSI exit threshold 45; ADX minimum 20; volume multiplier 1.2; stop 1.5 ATR; target 2R; optional trailing after 1R; maximum holding 12 completed candles; exit by 15:15 IST.
- Make all values configurable.

LONG ENTRY
- RSI crosses from at/below 55 to above 55 on a completed candle.
- Close is above EMA50.
- ADX is above 20.
- Current completed-candle volume is greater than 1.2 times its 20-candle average.
- Require valid, warmed-up indicator data and valid market data.

EXIT
- RSI falls below 45, or stop-loss, target, maximum holding period or mandatory end-of-day exit is reached.
- Do not add short selling unless separately requested.

IMPLEMENTATION
- Read and follow `prompts/Dhan_common_prompt.md` in full before coding; it is the mandatory common specification.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Resolve instruments and security IDs from verified Dhan instrument data.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE modes, common risk controls, realistic costs, order reconciliation, recovery and low-memory design.
- Include this complete strategy prompt and the common prompt in the README; explain RSI, EMA, ADX, volume and all signal formulas.
- Do not fabricate historical data or results.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 03. Supertrend

**GitHub repository:** `03srp-ai-supertrend`  
**GitHub URL:** https://github.com/mynamerahulkumar/03srp-ai-supertrend

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity trading application using a Supertrend trend-following strategy.

INSTRUMENTS AND CONFIGURATION
- NSE equity stocks only; no options, futures or crypto.
- Configure STOCK_WATCHLIST and optional verified NIFTY50/NIFTY100 universe in `.env`; MANUAL selection is the default.
- Defaults: 5-minute candles; Supertrend ATR period 10 and multiplier 3; EMA50 trend filter; ATR14 for risk; maximum permitted stop distance 1.5 ATR; target 2R; Supertrend trailing exit; mandatory exit by 15:15 IST.
- Make all indicator and risk parameters configurable.

LONG ENTRY
- Enter only on a completed-candle Supertrend flip from bearish to bullish.
- The candle close must be above EMA50.
- Calculate the initial stop using the Supertrend line.
- Skip the trade if the distance from entry to the Supertrend stop exceeds the configured maximum of 1.5 ATR or is invalid.

EXIT
- Exit on a completed-candle bearish Supertrend flip / applicable Supertrend stop, fixed 2R target, or mandatory end-of-day exit.
- Never widen the initial stop. Apply trailing only according to the configured Supertrend rule.
- No short selling unless separately specified.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` completely and obey it as the shared specification.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Use verified Dhan instrument data and configurable symbols.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE modes, common risk controls, realistic charges/slippage, reconciliation, recovery and bounded memory.
- Document Supertrend formulas, ATR bands, flip logic, worked examples and every `.env` variable in README.
- Never invent DhanHQ SDK methods or claim unperformed tests.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 04. Bollinger Mean Reversion

**GitHub repository:** `04srp-ai-bollinger-mean-reversion`  
**GitHub URL:** https://github.com/mynamerahulkumar/04srp-ai-bollinger-mean-reversion

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity application using Bollinger Band Mean Reversion.

INSTRUMENTS AND CONFIGURATION
- NSE equity stocks only; no options, futures or crypto.
- Configure a custom stock watchlist or verified NIFTY50 universe in `.env`; manual selection is default.
- Defaults: 15-minute candles; Bollinger period 20 and standard-deviation multiplier 2; RSI14; ADX14; ATR14; RSI entry threshold 35; ADX maximum 20; stop 1.5 ATR; maximum holding 8 completed candles; exit by 15:15 IST.
- Make parameters configurable.

LONG ENTRY
- On the previous completed candle, close was below its lower Bollinger Band.
- On the current completed candle, close returns above the current lower Bollinger Band.
- RSI is below 35 and ADX is below 20.
- Use only completed candles and correctly aligned indicator values.

EXIT
- Primary profit exit is the middle Bollinger Band.
- Also exit on stop-loss, maximum holding period or mandatory end-of-day exit.
- Enter only if the middle-band target offers positive reward and meets a configurable minimum reward/risk ratio; otherwise skip.
- Do not add short trades unless separately specified.

IMPLEMENTATION
- Read and follow `prompts/Dhan_common_prompt.md` in full.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Validate instruments through verified Dhan data; keep symbols and strategy settings in `.env`.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE modes with common risk, order-safety, costs and recovery.
- Explain Bollinger calculations, mean-reversion conditions, target feasibility and examples in README.
- Do not fabricate market data or performance.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 05. Opening Range Breakout (ORB)

**GitHub repository:** `05srp-ai-opening-range-breakout`  
**GitHub URL:** https://github.com/mynamerahulkumar/05srp-ai-opening-range-breakout

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity application using Opening Range Breakout (ORB).

INSTRUMENTS AND CONFIGURATION
- NSE equity stocks, preferably a configured/verified NIFTY50 watchlist; no options, futures or crypto.
- Defaults: 5-minute candles; opening range 09:15–09:30 IST; VWAP; EMA20; ATR14; Volume SMA20; volume multiplier 1.5; entry window 09:30–14:00 IST; maximum 2 trades per stock per day; exit by 15:15 IST.
- Configure watchlist, time windows, indicators, risk and trade limits in `.env`.

LONG ENTRY
- Build the opening-range high and low from completed candles between 09:15 and 09:30 IST.
- After the range is complete, enter long only when a completed candle closes above the opening-range high, above session VWAP and EMA20, and volume is greater than 1.5 times its 20-candle average.
- Entry must occur within the configured entry window.
- Optional short below opening-range low may exist only behind an explicit disabled-by-default setting; verify broker/product permissions and applicable short-selling restrictions before enabling. Do not enable by default.

RISK AND EXIT
- Initial stop is the opposite opening-range boundary, but skip if stop distance exceeds configurable maximum (default 1.5 ATR).
- Target 2R. Enforce max 2 trades per stock per day and mandatory exit by 15:15 IST.
- Avoid repeated entries on the same breakout or same candle.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully and obey it.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Use verified Dhan instrument identifiers; keep stock names/watchlist configurable.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE, shared risk and order safeguards, realistic costs and recovery.
- Document opening-range construction, VWAP, entry window and edge cases including holidays and missing opening candles.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 06. VWAP Pullback

**GitHub repository:** `06srp-ai-vwap-pullback`  
**GitHub URL:** https://github.com/mynamerahulkumar/06srp-ai-vwap-pullback

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity application using VWAP Pullback.

INSTRUMENTS AND CONFIGURATION
- NSE equity stocks only; no options, futures or crypto.
- Configure stock watchlist in `.env`; manual selection default.
- Defaults: 5-minute candles; session VWAP; EMA20; RSI14; ATR14; Volume SMA20; stop 1.5 ATR; target 2R; optional trail after 1R; maximum holding 12 completed candles; exit by 15:15 IST.
- All parameters and instrument names must be configurable.

LONG ENTRY
- Price is above session VWAP and EMA20, establishing bullish context.
- Price pulls back toward VWAP or EMA20 and then produces a completed bullish bounce/confirmation candle.
- RSI is above 50.
- Apply configured volume and liquidity checks.
- Define the pullback and bullish confirmation mathematically in code and README; do not use vague discretionary logic.

EXIT
- Exit on stop, 2R target, configured trailing stop, maximum holding period or 15:15 IST.
- Optional inverse short setup must be disabled by default and separately validated before use.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` in full before coding.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Resolve instruments using verified Dhan data; no hardcoded IDs.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE modes and all common safety, risk, cost, logging and recovery requirements.
- Explain session VWAP reset, pullback definition and signal formulas in README.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 07. MACD Swing Trading

**GitHub repository:** `07srp-ai-macd-swing-trading`  
**GitHub URL:** https://github.com/mynamerahulkumar/07srp-ai-macd-swing-trading

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity delivery swing-trading application using MACD.

INSTRUMENTS AND CONFIGURATION
- NSE equity delivery/CNC only; no intraday short positions, options, futures or crypto.
- Configure a verified NIFTY100 or custom stock watchlist in `.env`; manual selection default.
- Defaults: daily candles; MACD 12/26/9; EMA20; SMA50; RSI14; ATR14; stop 2 ATR; target 3R; optional trailing after 1.5R; maximum holding 30 completed sessions; maximum 5 open positions.
- Make all parameters configurable.

LONG ENTRY
- MACD line crosses above signal line on a completed daily candle.
- Close is above EMA20 and SMA50.
- RSI is above 50.
- Use only completed daily candles; do not use the current incomplete daily candle.

EXIT
- Exit on MACD cross below signal, close below SMA50, stop-loss, target or maximum holding period.
- No overnight short positions. The strategy is delivery/CNC long-only unless the user explicitly changes the strategy prompt.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` completely and treat it as mandatory.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Use verified Dhan instruments and configurable watchlist.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE, common risk management, realistic costs, order reconciliation and recovery.
- Document daily-candle timing, indicator formulas, CNC implications, position limits and example trades in README.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 08. Donchian Breakout

**GitHub repository:** `08srp-ai-donchian-breakout`  
**GitHub URL:** https://github.com/mynamerahulkumar/08srp-ai-donchian-breakout

## Cursor prompt

Build an independent Python + DhanHQ rule-based NSE equity delivery swing-trading application using Donchian Channel Breakout.

INSTRUMENTS AND CONFIGURATION
- NSE equity delivery/CNC only; no options, futures, crypto or overnight short positions.
- Configure a verified NIFTY100 or custom stock watchlist in `.env`; manual selection default.
- Defaults: daily candles; Donchian entry lookback 20 sessions; exit lookback 10 sessions; EMA50; ATR14; Volume SMA20; volume multiplier 1.5; stop 2 ATR; target 3R; trail using previous 10-session low; maximum holding 40 sessions; maximum 5 open positions.
- Make all values configurable.

LONG ENTRY
- A completed daily candle closes above the highest high of the PREVIOUS 20 completed sessions.
- Exclude the current signal candle from the prior 20-session channel to prevent look-ahead bias.
- Close is above EMA50 and volume is greater than 1.5 times its 20-session average.

EXIT
- Exit when a completed daily candle closes below the previous 10-session Donchian low, or on stop, target or maximum holding period.
- Trail using the previous 10-session low, never widening the stop.
- Long-only delivery/CNC.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Resolve symbols and security IDs from verified Dhan instrument data.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with shared risk, cost, order-safety and recovery requirements.
- Document prior-channel calculation and demonstrate no look-ahead bias in README.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 09. Options Momentum Buying

**GitHub repository:** `09srp-ai-options-momentum-buying`  
**GitHub URL:** https://github.com/mynamerahulkumar/09srp-ai-options-momentum-buying

## Cursor prompt

Build an independent Python + DhanHQ rule-based options buying application for NIFTY, BANKNIFTY and eligible NSE stock options, subject to the exact common prompt and verified broker availability.

INSTRUMENTS AND CONFIGURATION
- Trade long options only: CE and/or PE as configured in `.env`.
- Configure OPTIONS_UNDERLYING, eligible stock-options watchlist, option type, expiry preference, ATM/ITM strike preference, strike distance, premium limits, volume, OI, spread and optional delta range.
- Defaults: underlying 5-minute candles; EMA9/EMA21; session VWAP; RSI14; ADX14; ATM or one-strike ITM; delta filter only if genuine reliable data exists.
- Resolve actual contract identifiers, lot size, tick size, expiry and strike from verified Dhan instrument data. Never guess.

SIGNALS
- CE buying: EMA9 above EMA21, underlying above VWAP, RSI above 55 and ADX above 20.
- PE buying: EMA9 below EMA21, underlying below VWAP, RSI below 45 and ADX above 20.
- Use completed underlying candles for signals, then validate the selected option contract's live quote, spread, volume, OI and premium before entry.

RISK AND EXIT
- Initial premium stop-loss 25% below entry premium; target 40% above entry premium.
- Exit on opposite underlying signal, stop, target or mandatory 15:15 IST exit.
- Maximum one directional option position per underlying.
- Position sizing must use actual premium, lot size and costs; never assume the underlying price is the option premium.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` completely.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with multi-check instrument validation and common safety controls.
- If reliable historical option prices are unavailable, disclose that and do not fabricate an options backtest. Document data limitations.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 10. Long Straddle

**GitHub repository:** `10srp-ai-long-straddle`  
**GitHub URL:** https://github.com/mynamerahulkumar/10srp-ai-long-straddle

## Cursor prompt

Build an independent Python + DhanHQ rule-based long straddle application for NIFTY and eligible NSE stock options, only where the broker confirms contracts and data are available.

INSTRUMENTS AND CONFIGURATION
- Buy one ATM CE and one ATM PE for the same configured underlying and same expiry.
- Configure underlying/watchlist, expiry preference, strike selection, maximum combined debit, minimum liquidity, maximum spread, lot quantity and risk in `.env`.
- Underlying signal timeframe: 15 minutes. Use ATR14, recent range/consolidation and a mathematically defined volatility-contraction/expansion condition.
- Validate both option legs independently from genuine broker instrument and quote data.

ENTRY
- Identify a narrow consolidation using configurable recent-range and ATR criteria.
- Enter only after a completed underlying 15-minute candle confirms range expansion according to a clearly defined configurable rule.
- Buy both ATM legs with matching underlying, expiry and intended quantity.
- Do not assume atomic two-leg fills. Track each leg and handle one-leg fills safely.

RISK AND EXIT
- Combined debit is the total actual entry cost of both legs, including quantities.
- Combined position stop-loss: 25% loss of initial combined debit.
- Combined target: 40% gain on initial combined debit.
- Maximum holding period: 12 completed 15-minute candles.
- Mandatory exit by 15:15 IST.
- Track each leg's fill, average price, open quantity and exit separately; implement emergency recovery for partial/failed legs.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully and obey it.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Never fabricate historical option prices or chain snapshots. If valid historical data for both legs is unavailable, mark the backtest unavailable rather than substituting underlying candles.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with common risk, margin, order and recovery protections.
- Document combined debit, payoff, costs, leg sequencing and recovery procedures.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 11. Long Strangle

**GitHub repository:** `11srp-ai-long-strangle`  
**GitHub URL:** https://github.com/mynamerahulkumar/11srp-ai-long-strangle

## Cursor prompt

Build an independent Python + DhanHQ rule-based long strangle application for NIFTY, BANKNIFTY and eligible NSE stock options, only where contracts/data are verified and supported.

INSTRUMENTS AND CONFIGURATION
- Buy one OTM CE and one OTM PE on the same underlying and same expiry.
- Configure underlyings, expiry, strike distance, optional delta band, premium limits, lot quantity, liquidity and spread limits in `.env`.
- Underlying timeframe: 15 minutes; ATR14 and configurable recent-range/consolidation measures.
- Preferred absolute delta range is 0.25–0.35 only when genuine reliable delta data is available. Otherwise use a configurable strike-distance rule and disclose that delta is unavailable.
- Resolve actual contracts, security IDs, expiry, strike, lot and tick size from verified Dhan data.

ENTRY
- Detect narrow consolidation using a documented configurable range/ATR rule.
- Enter after a completed 15-minute underlying candle confirms expansion.
- Validate both legs before entry and handle non-atomic fills safely.

RISK AND EXIT
- Combined debit is based on actual premiums and quantities for both legs.
- Combined debit stop-loss: 25%.
- Combined debit target: 50%.
- Maximum holding: 12 completed 15-minute candles.
- Mandatory exit by 15:15 IST.
- Independently track both legs, partial fills, rejected orders and emergency recovery.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- No fabricated historical option prices, Greeks or chain data. If historical data is insufficient, state that backtesting is unavailable.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE plus common risk and broker safety.
- Explain strangle strike selection, combined payoff, transaction costs and leg risk in README.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 12. Bull Call Spread and Bear Put Spread

**GitHub repository:** `12srp-ai-bull-call-bear-put-spread`  
**GitHub URL:** https://github.com/mynamerahulkumar/12srp-ai-bull-call-bear-put-spread

## Cursor prompt

Build an independent Python + DhanHQ defined-risk debit vertical-spread application for NIFTY, BANKNIFTY and eligible NSE stock options.

INSTRUMENTS AND CONFIGURATION
- Support Bull Call Spread and Bear Put Spread, controlled by a `.env` strategy selector.
- Underlying timeframe: 15 minutes; EMA20, EMA50, RSI14 and ADX14.
- Configure underlyings, expiry, long-leg strike selection, spread width/offset, lot quantity, liquidity, spread and maximum debit in `.env`.
- Both legs must use the same underlying, expiry and lot quantity. Verify all contracts from Dhan instrument data.

BULL CALL ENTRY
- EMA20 above EMA50, RSI above 55 and completed-candle bullish confirmation.
- Buy ATM or slightly ITM CE and sell a higher-strike CE of the same expiry.

BEAR PUT ENTRY
- EMA20 below EMA50, RSI below 45 and completed-candle bearish confirmation.
- Buy ATM or slightly ITM PE and sell a lower-strike PE of the same expiry.

PAYOFF AND EXIT
- Calculate net debit from actual leg prices and quantities.
- For a standard same-expiry vertical spread: max loss is net debit multiplied by the applicable contract quantity/multiplier; max profit is (spread width minus net debit) multiplied by that quantity; calculate breakeven separately for calls and puts.
- Validate that net debit is positive and less than spread width after applying the correct units and contract multiplier.
- Stop when loss reaches 50% of initial maximum possible loss; target when 50% of maximum possible profit is achieved. Define the measurement precisely and use combined spread P&L after costs.
- Exit before expiry and close both legs safely. Never intentionally leave the short leg naked.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with common multi-leg risk, margin, reconciliation and recovery safeguards.
- If historical option leg prices are unavailable, do not fabricate backtests.
- Explain both payoff profiles, formulas, leg execution order and failure recovery in README.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 13. Bull Put Spread and Bear Call Spread

**GitHub repository:** `13srp-ai-bull-put-bear-call-spread`  
**GitHub URL:** https://github.com/mynamerahulkumar/13srp-ai-bull-put-bear-call-spread

## Cursor prompt

Build an independent Python + DhanHQ defined-risk credit vertical-spread application for NIFTY, BANKNIFTY and eligible NSE stock options.

INSTRUMENTS AND CONFIGURATION
- Support Bull Put Credit Spread and Bear Call Credit Spread, controlled by `.env`.
- Underlying timeframe: 15 minutes; EMA20, EMA50, RSI14 and ADX14.
- Configure underlyings, expiry, short-leg strike/delta preference, protective-leg offset, quantity, minimum credit, liquidity and spread limits in `.env`.
- Use short-leg absolute delta 0.15–0.25 only if genuine reliable delta data is available; otherwise use a configured strike-distance rule and disclose limitation.
- Same underlying and expiry for both legs. Verify every contract and lot size.

BULL PUT ENTRY
- Underlying price above EMA20 and EMA50, RSI above 55 and bullish confirmation.
- Sell an OTM PE and buy a lower-strike protective PE of the same expiry.

BEAR CALL ENTRY
- Underlying price below EMA20 and EMA50, RSI below 45 and bearish confirmation.
- Sell an OTM CE and buy a higher-strike protective CE of the same expiry.

PAYOFF AND EXIT
- Calculate initial net credit from actual fills and quantities.
- Calculate maximum defined loss for each spread from width minus net credit, with correct contract multiplier and costs.
- Stop when spread loss reaches 1.5 times initial net credit, but never allow calculated risk to exceed the defined maximum loss; apply conservative slippage and exit safeguards.
- Target 50% of initial net credit captured.
- Exit before expiry. Never open a naked short option and never intentionally leave a short leg without its protective long leg.
- Handle partial fills, failed protective orders and emergency recovery.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with common risk, margin and order-reconciliation safeguards.
- Do not fabricate historical option prices or results.
- Document credit-spread payoff, maximum loss, target/stop definitions and execution/recovery sequencing.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 14. Iron Condor

**GitHub repository:** `14srp-ai-iron-condor`  
**GitHub URL:** https://github.com/mynamerahulkumar/14srp-ai-iron-condor

## Cursor prompt

Build an independent Python + DhanHQ defined-risk Iron Condor application for NIFTY index options only, subject to verified broker support.

INSTRUMENTS AND CONFIGURATION
- NIFTY options only unless the strategy-specific user configuration explicitly expands scope.
- Underlying timeframe: 15 minutes; ADX14, ATR14, recent range, genuine ATM IV and IV percentile where available.
- Configure expiry, short-leg delta band, wing width, minimum net credit, maximum spread, liquidity, maximum risk and quantity in `.env`.
- Default entry filters: ADX below 20 and IV percentile above 40, but use IV percentile only if genuine reliable historical/current IV data is available. If unavailable, disable that filter and disclose it; never fabricate IV.
- Prefer short-leg absolute delta 0.15–0.20 only when reliable delta is available; otherwise use configured strike distance.

STRUCTURE AND ENTRY
- Same underlying and expiry for all four legs.
- Sell OTM CE and buy a farther OTM CE as protection.
- Sell OTM PE and buy a farther OTM PE as protection.
- Require range-bound conditions and validate liquidity, spread, margin and defined maximum loss for all four legs before entry.
- Never intentionally leave either short option naked.

RISK AND EXIT
- Calculate actual net credit from executed prices and quantities.
- Calculate maximum loss for call side, put side and overall structure using verified strikes, widths, quantities and contract multiplier.
- Stop at 1.5 times initial credit loss, bounded by the maximum defined loss and realistic execution costs.
- Target 50% of initial net credit captured.
- Exit before expiry. Independently track all four legs, partial fills and failed legs; implement emergency recovery.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with common multi-leg risk and order safety.
- If genuine historical option leg prices/chain data are unavailable, mark backtesting unavailable.
- Document payoff, wing width, margin, IV-data limitations and emergency leg-management procedures.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---

# 15. Options Chain and Open Interest

**GitHub repository:** `15srp-ai-options-chain-oi`  
**GitHub URL:** https://github.com/mynamerahulkumar/15srp-ai-options-chain-oi

## Cursor prompt

Build an independent Python + DhanHQ rule-based options buying application using options-chain and open-interest confirmation for NIFTY, BANKNIFTY and eligible NSE stock options, only where genuine data is available.

INSTRUMENTS AND CONFIGURATION
- Long CE and/or PE only, controlled by `.env`.
- Configure underlyings, eligible stock-options watchlist, expiry, ATM/one-strike-ITM preference, lot quantity, premium, minimum volume/OI and maximum bid-ask spread.
- Underlying timeframe: 5 minutes; VWAP, EMA20, PCR, call OI, put OI, OI changes, option volume, ATM IV and delta only where reliable.
- Use only genuine broker-supported option-chain/market data. Verify update timestamps and data freshness.

BULLISH CE SIGNAL
- Underlying is above VWAP and EMA20.
- PCR rises across three consecutive valid snapshots.
- Put OI increases relative to call OI according to a clearly defined configurable calculation.
- A completed underlying candle confirms bullish price action.
- Selected CE contract passes liquidity, spread, premium and instrument validation.

BEARISH PE SIGNAL
- Underlying is below VWAP and EMA20.
- PCR falls across three consecutive valid snapshots.
- Call OI increases relative to put OI according to a clearly defined configurable calculation.
- A completed underlying candle confirms bearish price action.
- Selected PE passes all contract validation.

RISK AND EXIT
- Premium stop-loss 25%; premium target 40%.
- Exit on opposite signal, stop, target or mandatory 15:15 IST exit.
- Use actual option premium and lot size for position sizing.
- Prevent repeated signals from the same snapshot/candle and stale OI data.

IMPLEMENTATION
- Read `prompts/Dhan_common_prompt.md` fully.
- Create exactly `main.py`, `.env`, `requirements.txt`, `README.md`.
- Verify actual availability, granularity and meaning of OI, OI change, PCR, IV and Greeks through documented Dhan interfaces. Do not invent endpoints or derive unavailable chain history.
- Backtest only with genuine historical chain snapshots and option prices. If unavailable, clearly report that this strategy cannot be validly backtested with available data.
- Implement BACKTEST, PAPER and explicitly confirmed LIVE with common risk and broker safeguards.
- Document PCR formula, OI snapshot timing, signal definitions, stale-data handling and data limitations.

**Mandatory final instruction:** Before coding, confirm that `prompts/Dhan_common_prompt.md` exists and has been read completely. If it is missing, stop and ask for it; do not silently proceed using assumptions. Then implement this strategy-specific application while satisfying every applicable common requirement. Do not create a GitHub repository unless explicitly instructed; use the repository name and URL above as the intended destination metadata.

---
