Below are **15 independent, copy-paste prompts** for Cursor or GitHub Copilot. Each prompt includes the common development requirements, so you can use any prompt independently without sending the Common Prompt separately.

All 15 applications will have:

- Exactly four files: `main.py`, `.env`, `requirements.txt`, `README.md`.
- Configurable BACKTEST, PAPER and LIVE modes.
- Configurable capital, timeframe, instruments, indicators, entry/exit rules and risk management.
- DhanHQ API integration using your installed DhanHQ Agent Skill.
- AWS Linux VM deployment instructions for a 1 GB RAM machine.
- No machine learning, deep learning, LLMs or predictive AI.
- No futures trading.

# **Common requirements included in all 15 prompts**

Each prompt instructs Copilot to:

1. Read `.agents/skills/dhanhq/SKILL.md` and relevant references before coding.
2. Use only verified DhanHQ SDK methods.
3. Create exactly four files and no additional files or folders.
4. Keep all strategy and execution settings configurable in `.env`.
5. Implement BACKTEST, PAPER and LIVE modes, with PAPER as the default.
6. Require explicit confirmation before LIVE orders.
7. Calculate position sizes using risk, capital, available funds and actual instrument specifications.
8. Include realistic trading costs, slippage, order handling, recovery and logging.
9. Provide complete README documentation, including the full prompt used.
10. Optimize for Python 3.10+ and approximately 1 GB RAM.

# **15 strategy prompts**

## **1. EMA Crossover Algo Trading**



Stock strategy

5-minute timeframe



# Build Strategy 1: EMA Crossover Algo Trading Application

Act as a senior Python algorithmic trading developer. Build a complete independent EMA Crossover trading application for NSE equity stocks using the DhanHQ API.

Follow all common development requirements specified below.

## Market

- NSE equity stocks.
- Configurable NIFTY 50 or custom stock watchlist.
- Intraday trading.
- Long-only by default.

## Indicators

- EMA 9.
- EMA 21.
- EMA 50.
- ATR 14.

## Timeframe

5-minute candles.

## Entry Rules

Generate a BUY signal when:

1. EMA 9 crosses above EMA 21 on a completed candle.
2. Closing price is above EMA 50.
3. No existing position exists in the instrument.
4. Liquidity, trading time, available capital and risk checks pass.

## Exit Rules

Exit when:

1. EMA 9 crosses below EMA 21.
2. Stop-loss is hit.
3. Target is reached.
4. Maximum holding period is reached.
5. Intraday exit time is reached.

## Risk Management

- Stop-loss: 1.5 × ATR below entry.
- Target: 2R.
- Optional trailing stop after 1R.
- Maximum holding period: 12 candles.
- Intraday exit by 15:15 IST.
- Never widen the stop-loss.

## Configurable Parameters

EMA periods, ATR period, ATR multiplier, target R multiple, timeframe, watchlist, capital, risk percentage, trading hours, maximum positions and maximum trades.

## Required Deliverables

Implement the complete application in exactly:

- main.py
- .env
- requirements.txt
- README.md

README must explain EMA crossover, calculations, example trades, entry/exit logic, backtesting, paper trading, live execution, P&L and charges, all functions, and deployment.

Implement BACKTEST, PAPER and LIVE modes. PAPER must be default. LIVE requires explicit confirmation.

Read `.agents/skills/dhanhq/SKILL.md` and relevant references before coding. Use documented DhanHQ methods only.

Apply the common requirements for risk controls, realistic execution, order recovery, logging, low-memory optimization and AWS deployment. Save this complete prompt in README.md. Do not create any other files.

## **2. RSI Momentum Trading**



Stock strategy

5-minute timeframe



# Build Strategy 2: RSI Momentum Algo Trading Application

Build an independent rule-based RSI Momentum trading application for NSE liquid equity stocks using DhanHQ.

## Market

NSE liquid stocks, preferably NIFTY 50 constituents. Long-only by default.

## Timeframe

5-minute candles.

## Indicators

- RSI 14.
- EMA 50.
- ADX 14.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. RSI crosses above 55.
2. Stock price is above EMA 50.
3. ADX is above 20.
4. Current completed candle volume is greater than 1.2 times average volume.
5. No existing position and all risk checks pass.

## Exit

- RSI falls below 45.
- Stop-loss is hit.
- Target is reached.
- Maximum holding period or end-of-day exit is reached.

## Risk Management

- Initial SL: 1.5 × ATR.
- Target: 2R.
- Optional trailing stop after 1R.
- Maximum holding: 12 candles.
- Exit intraday by 15:15 IST.

## Configuration

Expose RSI entry/exit thresholds, EMA period, ADX threshold, volume multiplier, ATR multiplier, target multiple, timeframe, watchlist, capital and risk settings in `.env`.

Implement exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE modes. PAPER is the default. LIVE requires explicit confirmation.

Read the installed DhanHQ skill and use only documented SDK methods. Include realistic costs, slippage, order verification, partial-fill handling, duplicate prevention, restart recovery and risk management.

Document the strategy, formulas, example trades, all functions, performance metrics, deployment and complete prompt in README.md.

Follow all common development requirements, including the Python 3.10+ and 1 GB RAM constraints. No additional files or folders.

## **3. Supertrend Trading**



Stock strategy

5-minute timeframe



# Build Strategy 3: Supertrend Algo Trading Application

Build an independent Supertrend rule-based intraday trading application for NSE equity stocks using DhanHQ.

## Market

NSE liquid equity stocks. Long-only by default.

## Timeframe

5-minute candles.

## Indicators

- Supertrend ATR period 10.
- Supertrend multiplier 3.
- EMA 50.
- ATR 14.

## BUY Entry

1. Supertrend changes from bearish to bullish on a completed candle.
2. Closing price is above EMA 50.
3. No existing position exists.
4. Instrument liquidity and risk checks pass.

## Exit

- Supertrend changes from bullish to bearish.
- Stop-loss is hit.
- Target is reached.
- End-of-day exit is reached.

## Risk Management

- Initial stop-loss: Supertrend line, provided its distance from entry does not exceed configurable maximum ATR risk (default 1.5 ATR).
- If the Supertrend line is too far away, skip the trade.
- Target: 2R.
- Trail using the Supertrend line.
- Never move the stop-loss farther away.
- Exit intraday by 15:15 IST.

## Configuration

Make ATR period, multiplier, EMA period, maximum ATR risk, target multiple, timeframe, watchlist and risk settings configurable.

Create exactly main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE modes, with PAPER default and explicit LIVE confirmation.

Read the installed DhanHQ skill and use verified SDK methods only. Implement all common safety, execution, cost, logging, recovery, backtesting and AWS deployment requirements.

Document every function, strategy calculation, example trade, configuration setting and complete prompt in README.md. No extra files or folders.

## **4. Bollinger Band Mean Reversion**



Stock strategy

15-minute timeframe



# Build Strategy 4: Bollinger Band Mean Reversion Algo Trading Application

Build a rule-based mean-reversion application for NSE liquid equity stocks using DhanHQ.

## Market

NSE liquid equity stocks. Long-only by default.

## Timeframe

15-minute candles.

## Indicators

- Bollinger Bands: 20 periods, 2 standard deviations.
- RSI 14.
- ADX 14.
- ATR 14.

## BUY Entry

1. Previous completed candle closes below its lower Bollinger Band.
2. Current completed candle closes back above its lower Bollinger Band.
3. RSI is below 35.
4. ADX is below 20.
5. All liquidity and risk checks pass.

## Exit

- Price reaches the middle Bollinger Band.
- Stop-loss is hit.
- Maximum holding period is reached.
- End-of-day exit is reached.

## Risk Management

- Stop-loss: 1.5 × ATR.
- Target: middle Bollinger Band, only when it offers a positive reward and meets the configurable minimum reward-risk requirement.
- Maximum holding period: 8 completed candles.
- Intraday exit by 15:15 IST.

## Configuration

Bollinger period, standard deviation, RSI threshold, ADX threshold, ATR multiplier, target settings, timeframe, watchlist and capital/risk settings must be configurable.

Implement exactly four files: main.py, .env, requirements.txt and README.md.

Support BACKTEST, PAPER and LIVE. PAPER default; LIVE requires explicit confirmation.

Use the installed DhanHQ skill, verified SDK methods and all common requirements for safe execution, realistic costs, position recovery, low memory and AWS deployment.

README must explain mean reversion, calculations, entry/exit examples, backtesting, all functions and deployment. Save this prompt in README.md. Do not create additional files or folders.

## **5. Opening Range Breakout (ORB)**



Stock strategy

5-minute timeframe



# Build Strategy 5: Opening Range Breakout Algo Trading Application

Build a rule-based Opening Range Breakout application for NSE liquid NIFTY 50 equity stocks using DhanHQ.

## Timeframe

5-minute candles.

## Opening Range

09:15–09:30 IST.

## Indicators

- Opening range high and low.
- VWAP.
- EMA 20.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. Completed candle closes above the opening range high.
2. Price is above VWAP.
3. Price is above EMA 20.
4. Volume exceeds 1.5 times average volume.
5. Entry occurs between 09:30 and 14:00 IST.

## Optional SHORT Entry

1. Price closes below opening range low.
2. Price is below VWAP and EMA 20.
3. Volume confirmation passes.

Short-selling must be disabled by default and only enabled when broker-supported product and intraday rules are verified.

## Exit and Risk

- Initial SL: opposite opening range boundary, only if distance is within configurable maximum ATR risk (default 1.5 ATR); otherwise skip.
- Target: 2R.
- Maximum 2 trades per stock per day.
- Exit intraday by 15:15 IST.

## Configuration

Opening range start/end, entry window, volume multiplier, EMA period, ATR settings, maximum risk, target multiple, watchlist and capital/risk settings.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE modes. PAPER default, LIVE confirmation mandatory.

Read the installed DhanHQ skill and use documented APIs. Apply all common execution, cost, risk, recovery, logging and AWS deployment requirements.

README must explain opening-range calculation, entry/exit, example trades, backtesting, functions and deployment. Include the full prompt. No additional files or folders.

## **6. VWAP Pullback Trading**



Stock strategy

5-minute timeframe



# Build Strategy 6: VWAP Pullback Algo Trading Application

Build a rule-based VWAP pullback trading application for NSE liquid equity stocks using DhanHQ.

## Timeframe

5-minute candles.

## Indicators

- Session VWAP.
- EMA 20.
- RSI 14.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. Price is above session VWAP.
2. Price is above EMA 20.
3. Price pulls back toward VWAP or EMA 20.
4. A completed bullish candle confirms the bounce.
5. RSI is above 50.
6. Volume and liquidity checks pass.

## Optional SHORT Entry

Use the inverse conditions:

- Price below VWAP and EMA 20.
- Pullback toward either reference level.
- Bearish completed candle.
- RSI below 50.

Disabled by default; only enable if broker-supported short selling is verified.

## Exit and Risk

- SL: 1.5 × ATR.
- Target: 2R.
- Optional trailing stop after 1R.
- Maximum holding: 12 candles.
- Intraday exit by 15:15 IST.

## Configuration

VWAP settings, EMA, RSI, ATR, volume multiplier, pullback tolerance, stop-loss, target, timeframe and watchlist must be configurable.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Support BACKTEST, PAPER and LIVE, with PAPER default and LIVE confirmation.

Read DhanHQ skill and relevant references. Use only verified SDK methods. Implement all common safety, trading costs, order handling, logging, recovery and AWS requirements.

Document formulas, examples, all functions, configuration and deployment in README.md. Include the complete prompt. Do not create extra files or folders.

## **7. MACD Swing Trading**



Stock strategy

Daily timeframe



# Build Strategy 7: MACD Swing Trading Application

Build a rule-based positional equity trading application for NSE stocks using DhanHQ.

## Market

NSE liquid NIFTY 100 equity stocks.

## Timeframe

Daily candles.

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

- MACD crosses below signal line.
- Daily close falls below SMA 50.
- Stop-loss is hit.
- Target or maximum holding period is reached.

## Risk Management

- Initial SL: 2 × ATR.
- Target: 3R.
- Optional trailing stop after 1.5R.
- Maximum holding period: 30 trading sessions.
- Delivery/CNC only.
- No overnight short positions.
- Maximum 5 open positions.

## Configuration

MACD periods, EMA/SMA periods, RSI threshold, ATR multiplier, target multiple, maximum holding period, watchlist, capital and risk settings.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE modes. PAPER default, explicit LIVE confirmation.

Read DhanHQ skill and verify product types and historical data support. Use only documented SDK methods.

Apply all common requirements for risk, costs, recovery, logging, low-memory operation and AWS deployment.

README must explain swing trading, calculations, example trades, delivery execution, all functions, configuration and deployment. Include the full prompt. No extra files or folders.

## **8. Donchian Channel Breakout**



Stock strategy

Daily timeframe



# Build Strategy 8: Donchian Channel Breakout Algo Trading Application

Build a rule-based Donchian Channel breakout swing trading application for NSE liquid stocks using DhanHQ.

## Market

NSE liquid NIFTY 100 stocks.

## Timeframe

Daily candles.

## Indicators

- Donchian entry period: 20.
- Donchian exit period: 10.
- EMA 50.
- ATR 14.
- Volume SMA 20.

## BUY Entry

1. Completed daily candle closes above the previous 20-session Donchian high.
2. Price is above EMA 50.
3. Volume is greater than 1.5 times average volume.
4. Instrument liquidity and risk checks pass.

Use the previous 20 completed sessions for the breakout calculation, excluding the current candle to avoid look-ahead bias.

## Exit

- Daily close falls below the previous 10-session Donchian low.
- Stop-loss is hit.
- Target or maximum holding period is reached.

## Risk Management

- Initial SL: 2 × ATR.
- Target: 3R.
- Trail using the previous 10-session Donchian low.
- Never widen stop-loss.
- Maximum holding period: 40 sessions.
- Delivery/CNC only.
- Maximum 5 positions.

## Configuration

Entry and exit periods, EMA, ATR, volume threshold, target multiple, watchlist, holding period and risk settings.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE with PAPER default and explicit LIVE confirmation.

Read DhanHQ skill and use verified SDK methods. Apply all common development, execution, cost, safety, recovery and AWS deployment requirements.

README must explain channel calculations, example trades, all functions, backtesting and deployment. Include this complete prompt. Do not create extra files or folders.

# **Options trading strategies**

For all options strategies, validate current contract specifications, expiry, lot size, liquidity, margin and order execution support. Never assume historical option-chain data exists.

## **9. CE/PE Momentum Buying**



Options strategy

5-minute underlying timeframe



# Build Strategy 9: CE/PE Momentum Buying Application

Build a rule-based options buying application using DhanHQ for NIFTY, BANKNIFTY and eligible NSE stock options.

Do not trade futures.

## Underlying Timeframe

5-minute candles.

## Indicators

- EMA 9.
- EMA 21.
- VWAP.
- RSI 14.
- ADX 14.

## CE BUY Signal

1. EMA 9 is above EMA 21.
2. Underlying price is above VWAP.
3. RSI is above 55.
4. ADX is above 20.
5. Completed-candle confirmation and liquidity checks pass.

## PE BUY Signal

1. EMA 9 is below EMA 21.
2. Underlying price is below VWAP.
3. RSI is below 45.
4. ADX is above 20.
5. Completed-candle confirmation and liquidity checks pass.

## Contract Selection

- ATM or one-strike ITM.
- Configurable delta range: 0.45–0.60, when reliable delta data is available.
- Validate expiry, lot size, volume, open interest and bid-ask spread.
- Avoid illiquid contracts and excessive spreads.

## Risk Management

- Stop-loss: 25% of entry premium.
- Target: 40% of entry premium.
- Exit on opposite underlying signal.
- Exit intraday by 15:15 IST.
- Maximum one directional position per underlying by default.
- Position sizing based on premium risk, lot size and available capital.

## Configuration

Underlying watchlist, expiry selection, strike selection, delta range, timeframe, indicator periods, premium stop-loss, target, capital, risk and trading hours.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE. PAPER default; LIVE requires explicit confirmation.

Read DhanHQ skill and verify options instrument, order, quote and position methods. Apply all common safety, execution, costs, recovery, logging and AWS requirements.

README must include an example CE and PE trade, premium calculations, option charges, functions, backtesting limitations and deployment. Include full prompt. No extra files or folders.

## **10. Long Straddle**



Options strategy

15-minute timeframe



# Build Strategy 10: Long Straddle Options Trading Application

Build a rule-based Long Straddle application for NIFTY and eligible NSE stock options using DhanHQ.

## Strategy

Buy one ATM CE and one ATM PE of the same underlying and expiry.

## Timeframe

15-minute underlying candles.

## Indicators and Conditions

- ATR 14.
- Recent trading range.
- Volatility contraction.
- Volatility expansion confirmation.
- Configurable consolidation thresholds.

## Entry

1. Detect a sufficiently narrow consolidation range.
2. Detect a subsequent confirmed volatility expansion or breakout condition.
3. Select ATM CE and PE with the same valid expiry.
4. Validate both legs' liquidity, premium, spread, lot size and margin.
5. Execute only when the combined debit and risk are within limits.

## Exit and Risk

- Calculate combined entry debit.
- Stop-loss: 25% loss of combined debit.
- Target: 40% gain on combined debit.
- Maximum holding: 12 completed 15-minute candles.
- Exit intraday by 15:15 IST.

## Multi-Leg Safety

- Track each leg independently.
- Handle partial fills.
- Do not assume both legs execute together.
- Define safe recovery and emergency exit if only one leg fills.
- Calculate total payoff using actual executed prices and quantities.

## Configuration

Underlying, expiry, ATM selection, consolidation thresholds, ATR period, combined debit limits, SL, target, maximum holding period, capital and risk settings.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE, with PAPER default and explicit LIVE confirmation.

Read DhanHQ skill and verify actual API support for both legs and historical data. Do not fabricate historical option prices.

Follow all common requirements. README must explain straddle payoff, example trades, maximum loss, charges, execution, functions and deployment. Include full prompt. No additional files or folders.

## **11. Long Strangle**



Options strategy

15-minute timeframe



# Build Strategy 11: Long Strangle Options Trading Application

Build an independent rule-based Long Strangle options application using DhanHQ.

## Market

NIFTY, BANKNIFTY and eligible NSE stock options.

## Timeframe

15-minute underlying candles.

## Strategy

Buy:

- One OTM CE.
- One OTM PE.
- Same underlying and expiry.

## Contract Selection

- Target absolute delta: 0.25–0.35 for each leg, when reliable delta data is available.
- Configurable strike distance.
- Validate expiry, lot size, liquidity, bid-ask spread, premium and margin.

## Entry Conditions

1. Detect consolidation using ATR 14 and recent price ranges.
2. Confirm volatility expansion or breakout conditions.
3. Check combined option premium and liquidity.
4. Validate that both legs can be executed within configured risk limits.

## Exit and Risk

- Combined debit-based stop-loss: 25%.
- Combined debit-based target: 50%.
- Maximum holding period: 12 completed 15-minute candles.
- Intraday exit by 15:15 IST.

## Execution Safety

- Track CE and PE separately.
- Handle partial fills.
- Never leave an unintended naked position without a defined recovery procedure.
- Calculate combined P&L from actual fills.

## Configuration

Underlying, expiry, strike selection, delta range, ATR, consolidation thresholds, premium limit, SL, target, capital and risk.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Support BACKTEST, PAPER and LIVE. PAPER default and explicit LIVE confirmation.

Read the DhanHQ skill and verify supported methods. Never invent historical option-chain data or prices.

Follow all common requirements for realistic execution, costs, recovery, logging, low memory and AWS deployment. Explain payoff, example trade, risk, charges and all functions in README. Include complete prompt. No extra files or folders.

## **12. Bull Call Spread / Bear Put Spread**



Options strategy

15-minute timeframe



# Build Strategy 12: Bull Call Spread and Bear Put Spread Application

Build a rule-based defined-risk options spread trading application using DhanHQ.

## Market

NIFTY, BANKNIFTY and eligible NSE stock options.

## Underlying Timeframe

15-minute candles.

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

## Payoff and Risk

Calculate:

- Net debit.
- Maximum loss.
- Maximum profit.
- Breakeven.
- Spread width.
- Actual transaction costs.

For debit spreads:

- Maximum loss = net debit × quantity multiplier.
- Maximum profit = (spread width − net debit) × quantity multiplier, subject to contract specifications.

## Exit

- Stop-loss: 50% of the initial maximum possible loss.
- Target: 50% of maximum possible profit.
- Exit before expiry according to configurable time.
- Close both legs safely.

## Configuration

Underlying, expiry, strike selection, spread width, EMA periods, RSI thresholds, stop-loss, target, capital and risk.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE with PAPER default and explicit LIVE confirmation.

Read DhanHQ skill and verify spread order capabilities. Handle partial fills and never leave unintended naked positions.

Follow all common requirements. Document payoff diagrams or calculations, example spreads, charges, functions, backtesting and AWS deployment. Include the complete prompt in README. No extra files or folders.

## **13. Bull Put Spread / Bear Call Spread**



Options strategy

15-minute timeframe



# Build Strategy 13: Bull Put Spread and Bear Call Spread Application

Build a defined-risk credit spread options trading application using DhanHQ.

## Market

NIFTY, BANKNIFTY and eligible NSE stock options.

## Underlying Timeframe

15-minute candles.

## Indicators

- EMA 20.
- EMA 50.
- RSI 14.
- ADX 14.

## Bull Put Spread

Entry:

1. Underlying price above EMA 20 and EMA 50.
2. RSI above 55.
3. Bullish price confirmation.
4. Sell OTM PE.
5. Buy a lower-strike protective PE of the same expiry.

Short option target absolute delta: 0.15–0.25, where reliable delta data is available.

## Bear Call Spread

Entry:

1. Underlying price below EMA 20 and EMA 50.
2. RSI below 45.
3. Bearish price confirmation.
4. Sell OTM CE.
5. Buy a higher-strike protective CE of the same expiry.

## Risk and Exit

- Calculate initial net credit and maximum defined loss.
- Stop-loss: initial loss of 1.5 times the net credit, bounded by maximum defined spread loss.
- Target: 50% of initial net credit.
- Exit before expiry using configurable time.
- No naked short options.

## Configuration

Underlying, expiry, delta range, spread width, EMA periods, RSI thresholds, credit target, stop-loss, capital and risk.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Support BACKTEST, PAPER and LIVE. PAPER default; LIVE confirmation required.

Read DhanHQ skill and verify order methods, margin and spread execution support. Handle partial fills, order rejections and safe recovery.

Apply all common requirements. README must explain credit spread payoff, maximum loss, example calculations, charges, all functions and deployment. Include complete prompt. No extra files or folders.

## **14. Iron Condor**



Options strategy

15-minute timeframe



# Build Strategy 14: Iron Condor Options Trading Application

Build an independent rule-based Iron Condor options trading application for NIFTY using DhanHQ.

## Market

NIFTY index options. No futures.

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

## Four-Leg Structure

- Sell OTM CE.
- Buy farther OTM CE.
- Sell OTM PE.
- Buy farther OTM PE.
- All four legs must use the same valid expiry.

Short-leg absolute delta target: 0.15–0.20 where reliable delta data is available.

## Risk and Exit

- Calculate initial net credit.
- Calculate maximum loss on each side and for the entire structure.
- Stop-loss: 1.5 times initial net credit loss, bounded by defined maximum loss.
- Target: 50% of initial net credit.
- Exit before expiry.
- No naked short positions.

## Execution Safety

- Track all four legs individually.
- Validate margin and payoff before entry.
- Handle partial fills and rejected legs.
- Implement safe recovery if only some legs execute.
- Never assume simultaneous execution.

## Configuration

Underlying, expiry, short-leg delta, wing width, IV threshold, ADX threshold, stop-loss, target, capital and risk.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Implement BACKTEST, PAPER and LIVE with PAPER default and explicit LIVE confirmation.

Read DhanHQ skill and verify API capabilities. Never fabricate historical IV or option prices.

Follow all common requirements. README must explain payoff, maximum loss, example calculations, charges, functions, backtesting and deployment. Include complete prompt. No extra files or folders.

## **15. Options Chain and Open Interest Strategy**



Options strategy

5-minute timeframe



# Build Strategy 15: Options Chain and Open Interest Algo Trading Application

Build an independent rule-based options-chain and open-interest trading application using DhanHQ.

## Market

NIFTY, BANKNIFTY and eligible NSE stock options.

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

## Risk Management

- Stop-loss: 25% of entry premium.
- Target: 40% of entry premium.
- Exit on opposite signal.
- Intraday exit by 15:15 IST.
- Position sizing based on premium risk and actual lot size.

## Historical Data and Backtesting

Only backtest using genuine historical options-chain snapshots and prices. If the broker does not provide sufficient historical OI data, clearly state that limitation. Do not reconstruct or fabricate historical OI values.

## Configuration

Underlying, watchlist, snapshot interval, PCR thresholds, OI change thresholds, EMA period, VWAP settings, expiry, strike selection, delta range, stop-loss, target, capital and risk.

Create exactly four files: main.py, .env, requirements.txt and README.md.

Support BACKTEST, PAPER and LIVE, with PAPER default and explicit LIVE confirmation.

Read the DhanHQ skill and relevant references. Use only documented APIs. Apply all common requirements for safety, execution, costs, logging, recovery, low-memory operation and AWS deployment.

README must explain PCR, OI, example calculations, entry/exit logic, all functions, data limitations, backtesting and deployment. Include complete prompt. No additional files or folders.

# **Important final instructions for all 15 applications**

**Expected project structure**

**Current project directory**

`main.py`

Complete application

`.env`

All configurations

`requirements.txt`

Dependencies

`README.md`

Documentation + full prompt

**My recommended development order:**

1. EMA Crossover – validate basic stock order execution.
2. RSI Momentum and Supertrend – validate indicator-based signals.
3. VWAP and ORB – validate intraday logic.
4. MACD and Donchian – validate delivery/swing execution.
5. Options buying strategies.
6. Multi-leg options spreads and Iron Condor.
7. Options-chain/OI strategy.

**One important rule:** Backtest first, then paper trade, and only consider live trading after verifying execution, costs, slippage, risk controls and recovery. A strategy that performs well in a backtest is not necessarily profitable in live markets.