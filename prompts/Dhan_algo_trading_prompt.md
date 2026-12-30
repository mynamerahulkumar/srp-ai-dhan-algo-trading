# **SRP AI – 15 Complete GitHub Repository Prompts**

Below are the 15 prompts with your exact GitHub username and numbered repository names.

**GitHub profile:** [github.com/mynamerahulkumar](https://github.com/mynamerahulkumar?utm_source=chatgpt.com)

Each prompt contains:

- Exact GitHub repository name and URL.
- Complete strategy-specific requirements.
- Indicators and trading timeframes.
- Entry and exit conditions.
- Risk management.
- DhanHQ integration requirements.
- Four-file project structure.
- README documentation requirements.
- Instructions to follow the Master Common Prompt.

**Important:** Keep your uploaded Master Common Prompt available in Cursor. Each strategy prompt below must be used together with it. This avoids maintaining 15 different copies of the same common engineering requirements.

## **01. EMA Crossover Algo Trading**

GITHUB REPOSITORY

`01srp-ai-ema-crossover`

[Open GitHub repository](https://github.com/mynamerahulkumar/01srp-ai-ema-crossover?utm_source=chatgpt.com)

# SRP AI – Strategy 01: EMA Crossover Algo Trading

## GitHub Details

Repository Name: 01srp-ai-ema-crossover\
GitHub URL: [https://github.com/mynamerahulkumar/01srp-ai-ema-crossover](https://github.com/mynamerahulkumar/01srp-ai-ema-crossover)

## Objective

Build a complete, independent, configurable EMA Crossover algorithmic trading application for NSE equity stocks using Python and DhanHQ API.

Act as a senior Python algorithmic trading developer and follow the complete SRP AI Master Common Prompt provided in the project context.

## Market

- NSE equity stocks.
- Configurable NIFTY 50 or custom stock watchlist.
- Intraday trading.
- Long-only by default.

## Timeframe

5-minute candles.

## Indicators

- EMA 9.
- EMA 21.
- EMA 50.
- ATR 14.

## BUY Entry Rules

1. EMA 9 crosses above EMA 21 on a completed candle.
2. Closing price is above EMA 50.
3. No existing position exists in the instrument.
4. Liquidity, trading time, capital and risk checks pass.

## Exit Rules

1. EMA 9 crosses below EMA 21.
2. Stop-loss is hit.
3. Target is reached.
4. Maximum holding period is reached.
5. Mandatory intraday exit time is reached.

## Risk Management

- Stop-loss: 1.5 × ATR below entry.
- Target: 2R.
- Optional trailing stop after 1R.
- Maximum holding period: 12 candles.
- Mandatory exit by 15:15 IST.
- Never widen stop-loss.

## Configuration

Make the following configurable through .env:

- EMA periods.
- ATR period and multiplier.
- Target R multiple.
- Candle timeframe.
- Stock watchlist.
- Initial capital.
- Risk percentage.
- Trading hours.
- Maximum positions.
- Maximum trades per day.

## Execution Modes

Implement BACKTEST, PAPER and LIVE modes.\
PAPER must be the default.\
LIVE must require explicit confirmation.

## DhanHQ Integration

Read the installed DhanHQ Agent Skill and relevant references. Use documented SDK methods only.

Implement historical candles, market data, order placement, order verification, positions, funds and restart reconciliation wherever supported.

## Mandatory Project Structure

Create exactly:

1. main.py
2. .env
3. requirements.txt
4. README.md

Do not create any additional files or folders.

## README Requirements

Explain EMA crossover mathematics, indicator calculations, entry and exit logic, example trades, position sizing, charges, P&L, all functions, configuration, backtesting, paper trading, live execution and AWS Linux VM deployment.

Include the complete Master Common Prompt and this complete strategy prompt in README.md.

Apply all common safety, recovery, logging, low-memory and execution requirements.

Never fabricate historical data or profitability results.

## **02. RSI Momentum Trading**

GITHUB REPOSITORY

`02srp-ai-rsi-momentum`

[Open GitHub repository](https://github.com/mynamerahulkumar/02srp-ai-rsi-momentum?utm_source=chatgpt.com)

# SRP AI – Strategy 02: RSI Momentum Algo Trading

## GitHub Details

Repository Name: 02srp-ai-rsi-momentum\
GitHub URL: [https://github.com/mynamerahulkumar/02srp-ai-rsi-momentum](https://github.com/mynamerahulkumar/02srp-ai-rsi-momentum)

## Objective

Build a complete independent rule-based RSI Momentum trading application for NSE liquid equity stocks using Python and DhanHQ.

Follow the complete SRP AI Master Common Prompt.

## Market

- NSE liquid equity stocks, preferably NIFTY 50 constituents.
- Intraday trading.
- Long-only by default.

## Timeframe

5-minute candles.

## Indicators

- RSI 14.
- EMA 50.
- ADX 14.
- ATR 14.
- Volume SMA 20.

## BUY Entry Rules

1. RSI crosses above 55.
2. Closing price is above EMA 50.
3. ADX is above 20.
4. Completed candle volume is greater than 1.2 times average volume.
5. No existing position and all risk checks pass.

## Exit Rules

1. RSI falls below 45.
2. Stop-loss is hit.
3. Target is reached.
4. Maximum holding period is reached.
5. Mandatory end-of-day exit.

## Risk Management

- Initial stop-loss: 1.5 × ATR.
- Target: 2R.
- Optional trailing stop after 1R.
- Maximum holding period: 12 candles.
- Intraday exit by 15:15 IST.
- Never widen stop-loss.

## Configuration

Make RSI thresholds, EMA period, ADX threshold, volume multiplier, ATR period and multiplier, target multiple, timeframe, watchlist, capital, risk percentage and trading hours configurable through .env.

## Execution

Implement BACKTEST, PAPER and LIVE.\
PAPER must be default.\
LIVE requires explicit confirmation.

## DhanHQ Integration

Read the DhanHQ Agent Skill and use verified SDK methods only.

Implement realistic order execution, charges, slippage, position sizing, order verification, partial-fill handling, duplicate prevention and restart recovery.

## Project Structure

Create exactly main.py, .env, requirements.txt and README.md.

## README

Explain RSI calculations, momentum identification, all indicators, entry/exit conditions, example trades, risk calculations, charges, functions, configuration, backtesting, paper trading, live trading and AWS deployment.

Include the complete Master Common Prompt and this strategy-specific prompt.

No additional files or folders. Do not fabricate market data or performance results.

## **03. Supertrend Trading**

GITHUB REPOSITORY

`03srp-ai-supertrend`

[Open GitHub repository](https://github.com/mynamerahulkumar/03srp-ai-supertrend?utm_source=chatgpt.com)

# SRP AI – Strategy 03: Supertrend Algo Trading

## GitHub Details

Repository Name: 03srp-ai-supertrend\
GitHub URL: [https://github.com/mynamerahulkumar/03srp-ai-supertrend](https://github.com/mynamerahulkumar/03srp-ai-supertrend)

## Objective

Build a complete independent Supertrend-based intraday trading application for NSE equity stocks using Python and DhanHQ.

Follow the SRP AI Master Common Prompt.

## Market

NSE liquid equity stocks. Long-only by default.

## Timeframe

5-minute candles.

## Indicators

- Supertrend ATR period: 10.
- Supertrend multiplier: 3.
- EMA 50.
- ATR 14.

## BUY Entry Rules

1. Supertrend changes from bearish to bullish on a completed candle.
2. Closing price is above EMA 50.
3. No existing position exists.
4. Liquidity, capital and risk checks pass.

## Exit Rules

1. Supertrend changes from bullish to bearish.
2. Stop-loss is hit.
3. Target is reached.
4. Mandatory intraday exit is reached.

## Risk Management

- Initial stop-loss: Supertrend line.
- Maximum initial stop distance: configurable, default 1.5 ATR.
- Skip trades if the Supertrend line is too far away.
- Target: 2R.
- Trail using the Supertrend line.
- Never widen stop-loss.
- Exit by 15:15 IST.

## Configuration

Supertrend ATR period, multiplier, EMA period, maximum ATR risk, target multiple, timeframe, watchlist, capital, risk percentage and trading hours.

## Execution

Implement BACKTEST, PAPER and LIVE with PAPER default and explicit LIVE confirmation.

## DhanHQ Integration

Read the DhanHQ skill and use verified methods only. Implement market data, order execution, order verification, positions, funds and recovery wherever supported.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain Supertrend calculations, ATR, trend identification, example trades, entry/exit rules, risk management, functions, configuration, backtesting and AWS deployment.

Include both the Master Common Prompt and this strategy prompt.

No additional files or folders. Do not invent DhanHQ functionality or historical data.

## **04. Bollinger Band Mean Reversion**

GITHUB REPOSITORY

`04srp-ai-bollinger-mean-reversion`

[Open GitHub repository](https://github.com/mynamerahulkumar/04srp-ai-bollinger-mean-reversion?utm_source=chatgpt.com)

# SRP AI – Strategy 04: Bollinger Band Mean Reversion

## GitHub Details

Repository Name: 04srp-ai-bollinger-mean-reversion\
GitHub URL: [https://github.com/mynamerahulkumar/04srp-ai-bollinger-mean-reversion](https://github.com/mynamerahulkumar/04srp-ai-bollinger-mean-reversion)

## Objective

Build an independent rule-based Bollinger Band Mean Reversion application for NSE liquid equity stocks using DhanHQ.

Follow the complete SRP AI Master Common Prompt.

## Market

NSE liquid equity stocks. Long-only by default.

## Timeframe

15-minute candles.

## Indicators

- Bollinger Bands: 20 periods.
- Standard deviation: 2.
- RSI 14.
- ADX 14.
- ATR 14.

## BUY Entry Rules

1. Previous completed candle closes below its lower Bollinger Band.
2. Current completed candle closes back above its lower Bollinger Band.
3. RSI is below 35.
4. ADX is below 20.
5. Liquidity and risk checks pass.

## Exit Rules

1. Price reaches the middle Bollinger Band.
2. Stop-loss is hit.
3. Maximum holding period is reached.
4. Mandatory end-of-day exit.

## Risk Management

- Stop-loss: 1.5 × ATR.
- Target: middle Bollinger Band, only when it offers positive reward and meets configurable minimum reward-risk requirements.
- Maximum holding period: 8 completed candles.
- Exit by 15:15 IST.

## Configuration

Bollinger period, standard deviation, RSI threshold, ADX threshold, ATR multiplier, target settings, timeframe, watchlist, capital and risk percentage.

## Execution

BACKTEST, PAPER and LIVE. PAPER default. LIVE requires explicit confirmation.

## DhanHQ Integration

Use verified SDK methods. Implement realistic charges, slippage, order verification, partial-fill handling, risk controls and restart recovery.

## Project Structure

Create exactly main.py, .env, requirements.txt and README.md.

## README

Explain mean reversion, Bollinger calculations, example trades, entry/exit rules, risk calculations, all functions, configuration, backtesting and AWS deployment.

Include the complete common prompt and this strategy prompt.

No additional files or folders.

## **05. Opening Range Breakout (ORB)**

GITHUB REPOSITORY

`05srp-ai-opening-range-breakout`

[Open GitHub repository](https://github.com/mynamerahulkumar/05srp-ai-opening-range-breakout?utm_source=chatgpt.com)

# SRP AI – Strategy 05: Opening Range Breakout

## GitHub Details

Repository: 05srp-ai-opening-range-breakout\
URL: [https://github.com/mynamerahulkumar/05srp-ai-opening-range-breakout](https://github.com/mynamerahulkumar/05srp-ai-opening-range-breakout)

## Objective

Build a complete rule-based Opening Range Breakout application for NSE liquid NIFTY 50 stocks using Python and DhanHQ.

Follow the complete SRP AI Master Common Prompt.

## Market and timeframe

- NSE liquid NIFTY 50 equity stocks.
- Intraday trading.
- 5-minute candles.
- Long-only by default.

## Opening Range

09:15–09:30 IST. Calculate opening range high and low using completed candles in this period.

## Indicators

- Opening range high and low.
- VWAP.
- EMA 20.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. Completed candle closes above opening range high.
2. Price is above VWAP.
3. Price is above EMA 20.
4. Volume exceeds 1.5 times average volume.
5. Entry occurs between 09:30 and 14:00 IST.

## Optional SHORT Entry

1. Price closes below opening range low.
2. Price is below VWAP and EMA 20.
3. Volume confirmation passes.

Short selling must be disabled by default and enabled only after verifying broker-supported intraday product and short-selling rules.

## Exit and Risk

- Initial SL: opposite opening range boundary.
- Maximum permitted SL distance: configurable, default 1.5 ATR.
- Skip trades if stop distance exceeds maximum risk.
- Target: 2R.
- Maximum 2 trades per stock per day.
- Exit by 15:15 IST.

## Configuration

Opening range start/end, entry window, volume multiplier, EMA period, ATR settings, maximum risk, target multiple, watchlist, capital and risk percentage.

## Execution

Implement BACKTEST, PAPER and LIVE. PAPER default. LIVE requires explicit confirmation.

## DhanHQ Integration

Read the installed DhanHQ skill. Use verified API methods. Implement realistic execution, costs, slippage, order verification, recovery and logging.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain opening-range calculations, breakout identification, VWAP and EMA confirmation, worked trades, entry/exit logic, risk management, configuration, all functions, backtesting and AWS deployment.

Include the complete Master Common Prompt and this strategy prompt.

No additional files or folders. Never fabricate historical data or results.

## **06. VWAP Pullback Trading**

GITHUB REPOSITORY

`06srp-ai-vwap-pullback`

[Open GitHub repository](https://github.com/mynamerahulkumar/06srp-ai-vwap-pullback?utm_source=chatgpt.com)

# SRP AI – Strategy 06: VWAP Pullback Algo Trading

## GitHub Details

Repository: 06srp-ai-vwap-pullback\
URL: [https://github.com/mynamerahulkumar/06srp-ai-vwap-pullback](https://github.com/mynamerahulkumar/06srp-ai-vwap-pullback)

## Objective

Build an independent rule-based VWAP Pullback trading application for NSE liquid equity stocks using Python and DhanHQ.

Follow the complete SRP AI Master Common Prompt.

## Market and timeframe

- NSE liquid equity stocks.
- Intraday trading.
- 5-minute candles.
- Long-only by default.

## Indicators

- Session VWAP.
- EMA 20.
- RSI 14.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. Price is above session VWAP.
2. Price is above EMA 20.
3. Price pulls back towards VWAP or EMA 20 within configurable tolerance.
4. A completed bullish candle confirms the bounce.
5. RSI is above 50.
6. Volume and liquidity checks pass.

## Optional SHORT Entry

1. Price is below VWAP and EMA 20.
2. Price pulls back towards either reference level.
3. A completed bearish candle confirms rejection.
4. RSI is below 50.

Short selling is disabled by default. Verify broker support before enabling it.

## Exit and Risk

- SL: 1.5 × ATR.
- Target: 2R.
- Optional trailing stop after 1R.
- Maximum holding: 12 candles.
- Exit by 15:15 IST.
- Never widen stop-loss.

## Configuration

VWAP settings, EMA, RSI, ATR, volume multiplier, pullback tolerance, stop-loss, target, timeframe, watchlist, capital and risk settings.

## Execution

BACKTEST, PAPER and LIVE. PAPER default. LIVE confirmation mandatory.

## DhanHQ Integration

Use verified methods only. Implement realistic execution, costs, slippage, position sizing, order verification, partial fills, recovery and logging.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain VWAP calculations, pullback identification, worked trades, entry/exit conditions, all functions, configuration, backtesting, paper trading, live trading and AWS deployment.

Include the full Master Common Prompt and this strategy-specific prompt.

No additional files or folders.

## **07. MACD Swing Trading**

GITHUB REPOSITORY

`07srp-ai-macd-swing-trading`

[Open GitHub repository](https://github.com/mynamerahulkumar/07srp-ai-macd-swing-trading?utm_source=chatgpt.com)

# SRP AI – Strategy 07: MACD Swing Trading

## GitHub Details

Repository: 07srp-ai-macd-swing-trading\
URL: [https://github.com/mynamerahulkumar/07srp-ai-macd-swing-trading](https://github.com/mynamerahulkumar/07srp-ai-macd-swing-trading)

## Objective

Build an independent rule-based positional equity trading application for NSE stocks using DhanHQ.

Follow the complete SRP AI Master Common Prompt.

## Market and timeframe

- NSE liquid NIFTY 100 equity stocks.
- Daily candles.
- Positional swing trading.
- Delivery/CNC only.
- No overnight short positions.
- Maximum 5 open positions.

## Indicators

- MACD 12, 26, 9.
- EMA 20.
- SMA 50.
- RSI 14.
- ATR 14.

## BUY Entry

1. MACD crosses above its signal line on a completed daily candle.
2. Closing price is above EMA 20.
3. Closing price is above SMA 50.
4. RSI is above 50.
5. Capital, liquidity and risk checks pass.

## Exit

1. MACD crosses below its signal line.
2. Daily close falls below SMA 50.
3. Stop-loss is hit.
4. Target is reached.
5. Maximum holding period is reached.

## Risk Management

- Initial SL: 2 × ATR.
- Target: 3R.
- Optional trailing stop after 1.5R.
- Maximum holding period: 30 trading sessions.
- Delivery/CNC only.
- Maximum 5 positions.
- Never widen stop-loss.

## Configuration

MACD periods, EMA/SMA periods, RSI threshold, ATR multiplier, target multiple, holding period, watchlist, capital and risk percentage.

## Execution

Implement BACKTEST, PAPER and LIVE. PAPER default. LIVE confirmation mandatory.

## DhanHQ Integration

Verify delivery product types and historical data support. Use documented SDK methods. Implement realistic charges, execution, recovery and logging.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain MACD swing trading, indicator calculations, worked trades, delivery execution, risk management, configuration, all functions, backtesting and AWS deployment.

Include both complete prompts.

No additional files or folders. Do not claim profitability without actual backtest results.

## **08. Donchian Channel Breakout**

GITHUB REPOSITORY

`08srp-ai-donchian-breakout`

[Open GitHub repository](https://github.com/mynamerahulkumar/08srp-ai-donchian-breakout?utm_source=chatgpt.com)

# SRP AI – Strategy 08: Donchian Channel Breakout

## GitHub Details

Repository: 08srp-ai-donchian-breakout\
URL: [https://github.com/mynamerahulkumar/08srp-ai-donchian-breakout](https://github.com/mynamerahulkumar/08srp-ai-donchian-breakout)

## Objective

Build an independent rule-based Donchian Channel Breakout swing trading application for NSE liquid stocks using DhanHQ.

Follow the complete SRP AI Master Common Prompt.

## Market and timeframe

- NSE liquid NIFTY 100 stocks.
- Daily candles.
- Delivery/CNC only.
- Maximum 5 positions.
- No overnight short positions.

## Indicators

- Donchian entry period: 20.
- Donchian exit period: 10.
- EMA 50.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. Completed daily candle closes above previous 20-session Donchian high.
2. Price is above EMA 50.
3. Volume is greater than 1.5 times average volume.
4. Liquidity and risk checks pass.

Use the previous 20 completed sessions for the breakout calculation, excluding the current candle to prevent look-ahead bias.

## Exit

1. Daily close falls below previous 10-session Donchian low.
2. Stop-loss is hit.
3. Target is reached.
4. Maximum holding period is reached.

## Risk Management

- Initial SL: 2 × ATR.
- Target: 3R.
- Trail using previous 10-session Donchian low.
- Never widen stop-loss.
- Maximum holding period: 40 trading sessions.
- Delivery/CNC only.
- Maximum 5 positions.

## Configuration

Entry and exit periods, EMA period, ATR settings, volume threshold, target multiple, watchlist, holding period, capital and risk settings.

## Execution

BACKTEST, PAPER and LIVE. PAPER default and explicit LIVE confirmation.

## DhanHQ Integration

Use verified SDK methods and implement realistic execution, charges, slippage, order verification and restart recovery.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain Donchian calculations, breakout identification, worked trades, entry/exit rules, position sizing, functions, configuration, backtesting and AWS deployment.

Include the Master Common Prompt and this complete strategy prompt.

No additional files or folders.

## **09. CE/PE Momentum Buying**

GITHUB REPOSITORY

`09srp-ai-options-momentum-buying`

[Open GitHub repository](https://github.com/mynamerahulkumar/09srp-ai-options-momentum-buying?utm_source=chatgpt.com)

# SRP AI – Strategy 09: CE/PE Momentum Buying

## GitHub Details

Repository: 09srp-ai-options-momentum-buying\
URL: [https://github.com/mynamerahulkumar/09srp-ai-options-momentum-buying](https://github.com/mynamerahulkumar/09srp-ai-options-momentum-buying)

## Objective

Build an independent rule-based options buying application for NIFTY, BANKNIFTY and eligible NSE stock options using DhanHQ.

Follow the complete SRP AI Master Common Prompt. No futures trading.

## Market

- NIFTY options.
- BANKNIFTY options.
- Eligible NSE stock options.

## Underlying timeframe

5-minute candles.

## Indicators

- EMA 9.
- EMA 21.
- VWAP.
- RSI 14.
- ADX 14.

## CE BUY Entry

1. EMA 9 is above EMA 21.
2. Underlying price is above VWAP.
3. RSI is above 55.
4. ADX is above 20.
5. Completed-candle confirmation passes.
6. Option liquidity checks pass.

## PE BUY Entry

1. EMA 9 is below EMA 21.
2. Underlying price is below VWAP.
3. RSI is below 45.
4. ADX is above 20.
5. Completed-candle confirmation passes.
6. Option liquidity checks pass.

## Contract Selection

- ATM or one-strike ITM.
- Configurable delta range: 0.45–0.60, when reliable data is available.
- Validate expiry, lot size, volume, open interest and bid-ask spread.
- Avoid illiquid contracts.

## Risk Management

- Stop-loss: 25% of entry premium.
- Target: 40% of entry premium.
- Exit on opposite underlying signal.
- Mandatory exit by 15:15 IST.
- Maximum one directional position per underlying by default.
- Position sizing based on premium risk, actual lot size and available capital.

## Configuration

Underlying watchlist, expiry, strike selection, delta range, timeframe, indicator periods, premium SL, target, capital and risk.

## Execution

BACKTEST, PAPER and LIVE. PAPER default. LIVE requires explicit confirmation.

## DhanHQ Integration

Verify option instrument, quote, order and position methods. Never fabricate historical option prices.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain CE/PE selection, premium calculations, example trades, charges, risk management, functions, configuration, backtesting limitations and deployment.

Include both complete prompts.

No additional files or folders.

## **10. Long Straddle**

GITHUB REPOSITORY

`10srp-ai-long-straddle`

[Open GitHub repository](https://github.com/mynamerahulkumar/10srp-ai-long-straddle?utm_source=chatgpt.com)

# SRP AI – Strategy 10: Long Straddle Options Trading

## GitHub Details

Repository: 10srp-ai-long-straddle\
URL: [https://github.com/mynamerahulkumar/10srp-ai-long-straddle](https://github.com/mynamerahulkumar/10srp-ai-long-straddle)

## Objective

Build an independent rule-based Long Straddle application for NIFTY and eligible NSE stock options using DhanHQ.

Follow the complete SRP AI Master Common Prompt. No futures trading.

## Strategy

Buy:

- One ATM CE.
- One ATM PE.
- Both must have the same underlying and expiry.

## Timeframe

15-minute underlying candles.

## Indicators and Inputs

- ATR 14.
- Recent trading range.
- Volatility contraction.
- Volatility expansion confirmation.
- Configurable consolidation thresholds.

## Entry Rules

1. Detect a sufficiently narrow consolidation range.
2. Detect subsequent confirmed volatility expansion or breakout.
3. Select ATM CE and PE with the same valid expiry.
4. Validate both legs' liquidity, premium, spread, lot size and margin.
5. Enter only when combined debit and total risk are within configured limits.

## Exit and Risk Management

- Combined entry debit calculated from actual fills.
- Stop-loss: 25% loss of combined debit.
- Target: 40% gain on combined debit.
- Maximum holding: 12 completed 15-minute candles.
- Mandatory exit by 15:15 IST.

## Multi-Leg Safety

1. Track each leg independently.
2. Handle partial fills.
3. Never assume both legs execute together.
4. Implement safe recovery and emergency exit if only one leg fills.
5. Calculate combined P&L from actual executed prices and quantities.
6. Validate maximum possible loss and margin.

## Configuration

Underlying, expiry, ATM selection, consolidation thresholds, ATR period, combined debit limits, SL, target, holding period, capital and risk.

## Execution

BACKTEST, PAPER and LIVE. PAPER default and explicit LIVE confirmation.

## DhanHQ Integration

Verify actual API support for both legs and historical data. Do not fabricate historical option prices.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain straddle payoff, maximum loss, worked examples, charges, execution, all functions, configuration and backtesting limitations.

Include the complete Master Common Prompt and this strategy prompt.

No additional files or folders.

## **11. Long Strangle**

GITHUB REPOSITORY

`11srp-ai-long-strangle`

[Open GitHub repository](https://github.com/mynamerahulkumar/11srp-ai-long-strangle?utm_source=chatgpt.com)

# SRP AI – Strategy 11: Long Strangle Options Trading

## GitHub Details

Repository: 11srp-ai-long-strangle\
URL: [https://github.com/mynamerahulkumar/11srp-ai-long-strangle](https://github.com/mynamerahulkumar/11srp-ai-long-strangle)

## Objective

Build an independent rule-based Long Strangle options trading application using DhanHQ.

Follow the complete SRP AI Master Common Prompt. No futures trading.

## Market

- NIFTY options.
- BANKNIFTY options.
- Eligible NSE stock options.

## Timeframe

15-minute underlying candles.

## Strategy

Buy:

- One OTM CE.
- One OTM PE.
- Same underlying and expiry.

## Contract Selection

- Target absolute delta: 0.25–0.35 for each leg, when reliable data is available.
- Configurable strike distance.
- Validate expiry, lot size, liquidity, bid-ask spread, premium and margin.
- Avoid illiquid contracts.

## Entry Conditions

1. Detect consolidation using ATR 14 and recent price ranges.
2. Confirm volatility expansion or breakout.
3. Check combined option premium and liquidity.
4. Validate both legs against configured risk limits.

## Exit and Risk Management

- Combined debit-based stop-loss: 25%.
- Combined debit-based target: 50%.
- Maximum holding: 12 completed 15-minute candles.
- Mandatory intraday exit by 15:15 IST.

## Multi-Leg Execution Safety

1. Track CE and PE separately.
2. Handle partial fills and rejected orders.
3. Never leave unintended naked positions.
4. Implement emergency recovery.
5. Calculate combined P&L from actual fills.
6. Validate margin and maximum loss.

## Configuration

Underlying, expiry, strike selection, delta range, ATR, consolidation thresholds, premium limit, SL, target, capital and risk.

## Execution

BACKTEST, PAPER and LIVE. PAPER default. LIVE confirmation mandatory.

## DhanHQ Integration

Use documented SDK methods. Never fabricate historical option-chain data or prices.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain strangle payoff, maximum loss, worked examples, charges, multi-leg execution, functions, configuration, historical data limitations and AWS deployment.

Include both complete prompts.

No additional files or folders.

## **12. Bull Call Spread / Bear Put Spread**

GITHUB REPOSITORY

`12srp-ai-bull-call-bear-put-spread`

[Open GitHub repository](https://github.com/mynamerahulkumar/12srp-ai-bull-call-bear-put-spread?utm_source=chatgpt.com)

# SRP AI – Strategy 12: Bull Call Spread and Bear Put Spread

## GitHub Details

Repository: 12srp-ai-bull-call-bear-put-spread\
URL: [https://github.com/mynamerahulkumar/12srp-ai-bull-call-bear-put-spread](https://github.com/mynamerahulkumar/12srp-ai-bull-call-bear-put-spread)

## Objective

Build an independent rule-based defined-risk debit spread options trading application using DhanHQ.

Follow the complete SRP AI Master Common Prompt. Do not implement futures.

## Market

- NIFTY options.
- BANKNIFTY options.
- Eligible NSE stock options.

## Timeframe

15-minute underlying candles.

## Indicators

- EMA 20.
- EMA 50.
- RSI 14.
- ADX 14.

## Bull Call Spread Entry

1. EMA 20 is above EMA 50.
2. RSI is above 55.
3. Bullish underlying confirmation exists.
4. Buy ATM or slightly ITM CE.
5. Sell a higher-strike CE with the same expiry.

## Bear Put Spread Entry

1. EMA 20 is below EMA 50.
2. RSI is below 45.
3. Bearish underlying confirmation exists.
4. Buy ATM or slightly ITM PE.
5. Sell a lower-strike PE with the same expiry.

## Payoff and Risk Calculations

Calculate:

- Net debit.
- Maximum loss.
- Maximum profit.
- Breakeven.
- Spread width.
- Actual transaction costs.

For debit spreads:

Maximum loss = Net debit × quantity multiplier.

Maximum profit = (Spread width − Net debit) × quantity multiplier.

Use actual contract specifications and lot sizes.

## Exit and Risk Management

- Stop-loss: 50% of initial maximum possible loss.
- Target: 50% of maximum possible profit.
- Exit before expiry according to configurable time.
- Close both legs safely.
- Never leave unintended naked positions.

## Configuration

Underlying, expiry, strike selection, spread width, EMA periods, RSI thresholds, stop-loss, target, capital and risk.

## Execution

Implement BACKTEST, PAPER and LIVE. PAPER default. LIVE requires explicit confirmation.

## DhanHQ Integration

Verify spread order capabilities, margin, instrument specifications and execution support.

Handle partial fills, rejected orders, multi-leg recovery and actual executed prices.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain debit spread payoff, maximum loss, maximum profit, breakeven, worked examples, charges, all functions, configuration, backtesting and AWS deployment.

Include the complete Master Common Prompt and this strategy prompt.

No additional files or folders. Never fabricate option prices or backtest results.

## **13. Bull Put Spread / Bear Call Spread**

GITHUB REPOSITORY

`13srp-ai-bull-put-bear-call-spread`

[Open GitHub repository](https://github.com/mynamerahulkumar/13srp-ai-bull-put-bear-call-spread?utm_source=chatgpt.com)

# SRP AI – Strategy 13: Bull Put Spread and Bear Call Spread

## GitHub Details

Repository: 13srp-ai-bull-put-bear-call-spread\
URL: [https://github.com/mynamerahulkumar/13srp-ai-bull-put-bear-call-spread](https://github.com/mynamerahulkumar/13srp-ai-bull-put-bear-call-spread)

## Objective

Build an independent rule-based defined-risk credit spread options trading application using DhanHQ.

Follow the complete SRP AI Master Common Prompt. Do not implement futures or naked short options.

## Market

- NIFTY options.
- BANKNIFTY options.
- Eligible NSE stock options.

## Timeframe

15-minute underlying candles.

## Indicators

- EMA 20.
- EMA 50.
- RSI 14.
- ADX 14.

## Bull Put Spread Entry

1. Underlying price is above EMA 20 and EMA 50.
2. RSI is above 55.
3. Bullish price confirmation exists.
4. Sell OTM PE.
5. Buy a lower-strike protective PE with the same expiry.
6. Short option absolute delta target: 0.15–0.25, where reliable data is available.

## Bear Call Spread Entry

1. Underlying price is below EMA 20 and EMA 50.
2. RSI is below 45.
3. Bearish price confirmation exists.
4. Sell OTM CE.
5. Buy a higher-strike protective CE with the same expiry.
6. Short option absolute delta target: 0.15–0.25, where reliable data is available.

## Risk Management

- Calculate initial net credit.
- Calculate maximum defined loss.
- Stop-loss: initial loss of 1.5 times net credit, bounded by maximum defined spread loss.
- Target: 50% of initial net credit.
- Exit before expiry using configurable time.
- No naked short options.

## Configuration

Underlying, expiry, delta range, spread width, EMA periods, RSI thresholds, credit target, stop-loss, capital and risk.

## Execution

Implement BACKTEST, PAPER and LIVE. PAPER default. LIVE requires explicit confirmation.

## DhanHQ Integration

Verify order methods, margin and spread execution support.

Handle partial fills, rejected orders, insufficient margin and safe recovery. Validate protective-leg execution before considering the spread safely established.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain credit spread payoff, maximum loss, maximum profit, worked calculations, charges, all functions, configuration, backtesting and AWS deployment.

Include the complete Master Common Prompt and this strategy prompt.

No additional files or folders. Do not fabricate historical option data.

## **14. Iron Condor**

GITHUB REPOSITORY

`14srp-ai-iron-condor`

[Open GitHub repository](https://github.com/mynamerahulkumar/14srp-ai-iron-condor?utm_source=chatgpt.com)

# SRP AI – Strategy 14: Iron Condor Options Trading

## GitHub Details

Repository: 14srp-ai-iron-condor\
URL: [https://github.com/mynamerahulkumar/14srp-ai-iron-condor](https://github.com/mynamerahulkumar/14srp-ai-iron-condor)

## Objective

Build an independent rule-based Iron Condor options trading application for NIFTY using DhanHQ.

Follow the complete SRP AI Master Common Prompt. Do not implement futures.

## Market

NIFTY index options.

## Timeframe

15-minute underlying candles.

## Indicators and Inputs

- ADX 14.
- ATR 14.
- Historical ATM implied volatility.
- Historical IV percentile calculated only from genuine historical observations.
- Recent trading range.

## Entry Conditions

1. ADX is below 20.
2. IV percentile is above configurable threshold, default 40.
3. Underlying is range-bound.
4. All four option legs are liquid.
5. Margin and maximum loss are within risk limits.

Never fabricate historical IV observations.

## Four-Leg Structure

1. Sell OTM CE.
2. Buy farther OTM CE.
3. Sell OTM PE.
4. Buy farther OTM PE.
5. All four legs must use the same valid expiry.

Short-leg absolute delta target: 0.15–0.20 where reliable data is available.

## Risk Management

- Calculate initial net credit.
- Calculate maximum loss on each side and entire structure.
- Stop-loss: 1.5 times initial net credit loss, bounded by defined maximum loss.
- Target: 50% of initial net credit.
- Exit before expiry.
- No naked short positions.

## Four-Leg Execution Safety

1. Track all four legs individually.
2. Validate margin and maximum possible loss before entry.
3. Handle partial fills and rejected legs.
4. Implement safe recovery if only some legs execute.
5. Never assume simultaneous execution.
6. Calculate P&L using actual executed prices and quantities.
7. Safely close all legs.

## Configuration

Underlying, expiry, short-leg delta, wing width, IV threshold, ADX threshold, stop-loss, target, capital and risk.

## Execution

Implement BACKTEST, PAPER and LIVE. PAPER default and explicit LIVE confirmation.

## DhanHQ Integration

Verify API capabilities. Never fabricate historical IV, option prices or options-chain snapshots.

Implement realistic trading charges, slippage, risk controls, order verification, recovery and logging.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain Iron Condor structure, payoff, breakeven, maximum loss, example calculations, charges, all functions, configuration, backtesting limitations and AWS deployment.

Include the complete Master Common Prompt and this strategy prompt.

No additional files or folders.

## **15. Options Chain and Open Interest Strategy**

GITHUB REPOSITORY

`15srp-ai-options-chain-oi`

[Open GitHub repository](https://github.com/mynamerahulkumar/15srp-ai-options-chain-oi?utm_source=chatgpt.com)

# SRP AI – Strategy 15: Options Chain and Open Interest Algo Trading

## GitHub Details

Repository: 15srp-ai-options-chain-oi\
URL: [https://github.com/mynamerahulkumar/15srp-ai-options-chain-oi](https://github.com/mynamerahulkumar/15srp-ai-options-chain-oi)

## Objective

Build an independent rule-based options-chain and open-interest trading application using DhanHQ.

Follow the complete SRP AI Master Common Prompt. Do not implement futures.

## Market

- NIFTY options.
- BANKNIFTY options.
- Eligible NSE stock options.

## Underlying Timeframe

5-minute candles.

## Market Data Inputs

- Call open interest.
- Put open interest.
- Change in call open interest.
- Change in put open interest.
- Put-call ratio (PCR).
- Call and put volumes.
- ATM implied volatility.
- Option delta where reliable data is available.
- Underlying VWAP.
- Underlying EMA 20.

## Bullish CE Entry

1. Underlying is above VWAP.
2. Underlying is above EMA 20.
3. PCR rises across three valid consecutive snapshots.
4. Put OI increases relative to call OI.
5. Underlying price confirms bullish momentum.
6. Option contract liquidity and spread checks pass.

## Bearish PE Entry

1. Underlying is below VWAP.
2. Underlying is below EMA 20.
3. PCR falls across three valid consecutive snapshots.
4. Call OI increases relative to put OI.
5. Underlying price confirms bearish momentum.
6. Option contract liquidity and spread checks pass.

## Contract Selection

- ATM or one-strike ITM.
- Configurable delta range.
- Validate expiry, volume, OI, lot size and bid-ask spread.
- Avoid stale or conflicting snapshots.
- Validate timestamps of all market data.

## Risk Management

- Stop-loss: 25% of entry premium.
- Target: 40% of entry premium.
- Exit on opposite signal.
- Mandatory intraday exit by 15:15 IST.
- Position sizing based on premium risk and actual lot size.

## Historical Data and Backtesting

Use only genuine historical options-chain snapshots and prices.

If DhanHQ does not provide sufficient historical OI data, clearly report that limitation.

Do not reconstruct or fabricate historical OI, PCR, IV or option prices.

Clearly distinguish live market data, historical data, backtest data availability and paper trading data.

## Configuration

Underlying, watchlist, snapshot interval, PCR thresholds, OI change thresholds, EMA period, VWAP settings, expiry, strike selection, delta range, stop-loss, target, capital and risk.

## Execution

Implement BACKTEST, PAPER and LIVE. PAPER default and explicit LIVE confirmation.

## DhanHQ Integration

Read the DhanHQ Agent Skill and relevant references. Use documented API methods only.

Implement:

- Options-chain data validation.
- PCR calculation.
- OI change calculation.
- Snapshot timestamp validation.
- Duplicate snapshot prevention.
- Stale data detection.
- Signal generation.
- Contract selection.
- Risk management.
- Premium-based position sizing.
- Order verification and recovery.

## Project Structure

Exactly main.py, .env, requirements.txt and README.md.

## README

Explain PCR, OI, example calculations, entry/exit logic, all functions, data limitations, configuration, backtesting and AWS deployment.

Include the complete Master Common Prompt and this complete strategy-specific prompt.

No additional files or folders. Never fabricate historical OI or backtest results.

# **Final common instructions for all 15 repositories**

Use these instructions in addition to each strategy prompt.

# SRP AI – FINAL COMMON DEVELOPMENT INSTRUCTIONS

Apply the uploaded SRP AI Master Common Prompt to this repository.

## Mandatory project structure

Create exactly:

1. main.py
2. .env
3. requirements.txt
4. README.md

## Technical requirements

- Python 3.10+.
- DhanHQ API integration.
- Lightweight dependencies.
- AWS Linux VM deployment.
- Approximately 1 GB RAM.
- No machine learning.
- No deep learning.
- No LLM.
- No predictive AI.
- No futures.
- No cryptocurrency trading.

## Execution modes

- BACKTEST.
- PAPER (default).
- LIVE (explicit confirmation mandatory).

## Code quality

- Complete working functions.
- No pseudocode.
- No unfinished TODOs.
- Type hints where practical.
- Proper exception handling.
- Centralized configuration.
- Logging and recovery.
- No hardcoded strategy parameters.

## README

Include:

- Project overview.
- Complete Master Common Prompt.
- Complete strategy-specific prompt.
- Strategy explanation.
- Indicator formulas.
- Worked trading examples.
- Function-by-function documentation.
- .env configuration reference.
- BACKTEST instructions.
- PAPER instructions.
- LIVE instructions.
- Trading costs and P&L.
- AWS deployment.
- Troubleshooting.

## Final verification

Before completing development:

1. Check all imports.
2. Check every DhanHQ SDK call.
3. Validate all configuration.
4. Verify strategy calculations.
5. Check position sizing.
6. Verify risk management.
7. Verify BACKTEST does not place real orders.
8. Verify PAPER does not place real orders.
9. Verify LIVE confirmation.
10. Check order recovery.
11. Check partial-fill handling.
12. Check restart recovery.
13. Run syntax validation.
14. Confirm exactly four files exist.

Never claim live trading has been tested unless it actually has been.

Prioritize capital protection, execution reliability and correct calculations.

Deliver the complete application, not just a code skeleton.

## **Recommended implementation order**

| Phase | Repositories | Focus                   |
| ----- | ------------ | ----------------------- |
| 1     | 01–04        | Basic equity strategies |
| 2     | 05–06        | Intraday strategies     |
| 3     | 07–08        | Swing trading           |
| 4     | 09–11        | Options buying          |
| 5     | 12–14        | Multi-leg options       |
| 6     | 15           | Options chain and OI    |

**My recommendation:** First complete and paper-test `01srp-ai-ema-crossover`. Once the DhanHQ integration, position sizing, order reconciliation and execution engine are validated, use the same engineering standards for the remaining 14 independent applications. Do not assume that a successful stock strategy implementation automatically validates the more complex options strategies.