# **15 Independent Algo Trading Development Prompts – SRP AI**

These are the final revised prompts for Cursor / GitHub Copilot. Each prompt is intended to build one complete, independent application.

**Scope:** NSE stocks, stock options, NIFTY options and BANKNIFTY options only. No futures, no machine learning and no deep learning.

Every application must generate exactly four files:

1. `main.py`
2. `.env`
3. `requirements.txt`
4. `README.md`

Every README must contain the complete prompt used to generate that strategy, detailed code explanation, entry/exit logic, P&L calculations and step-by-step AWS Linux VM and Dhan Cloud deployment guidance (where supported).

## **Common requirements for all 15 prompts**

The following standards apply to every project:

- Read and use the installed DhanHQ Agent Skill at `.agents/skills/dhanhq/SKILL.md`.
- Use Python 3.10+ and documented DhanHQ SDK methods.
- Optimize for AWS Linux VM with 1 GB RAM.
- Use lightweight, rule-based strategies only.
- Default trading mode: `PAPER`.
- Support `BACKTEST`, `PAPER` and confirmed `LIVE` modes.
- Default risk: 0.5% per trade.
- Default daily loss limit: 1% of strategy capital.
- Every entry must have a valid stop-loss and take-profit.
- Handle rejected orders, partial fills, API failures and restarts.
- Reconcile actual Dhan positions before submitting new orders.
- Include brokerage, STT, exchange charges, GST, stamp duty and slippage in P&L calculations.
- Never assume an order or stop-loss has executed without checking broker status.
- Do not create additional Python files or folders.
- README must explain installation, execution, strategy logic, P&L, troubleshooting and deployment.

## **Part A – Stock trading strategies**

8 independent applications

# PROMPT 01 – EMA Crossover Algo Trading

Build a complete NSE Equity EMA Crossover Algo Trading application using Python and DhanHQ API.

## Strategy Configuration

- Market: NSE equity.
- Instruments: Configurable NIFTY 50 stocks.
- Timeframe: 5-minute candles.
- Indicators: EMA 9, EMA 21, EMA 50, ATR 14.

## Entry Rules

BUY:

1. EMA 9 crosses above EMA 21.
2. Closing price is above EMA 50.
3. Signal must be confirmed on a completed candle.

EXIT:

1. EMA 9 crosses below EMA 21.
2. Close the existing position.

Default to long-only equity trading. Optional intraday short selling must be explicitly enabled.

## Stop Loss and Take Profit

- Stop-loss: 1.5 × ATR(14).
- Take-profit: 2 × initial risk.
- Optional trailing SL after 1 × initial risk profit.
- Maximum holding time: 12 candles.
- Mandatory intraday exit: 15:15 IST.

Entry window: 09:30–14:45 IST.

## Risk Management

- Risk per trade: 0.5%.
- Maximum open positions: 2.
- Daily loss limit: 1%.
- Calculate quantity using actual stop-loss distance.

## Implementation

Implement Dhan authentication, security ID resolution, historical data, live candle processing, EMA calculations, signal generation, order execution, SL/TP monitoring, backtesting, paper trading and net P&L reporting.

## README

Save this complete prompt in README.md. Explain EMA calculations, crossover logic, code functions, numerical trade example, gross/net P&L, transaction charges, backtesting and complete AWS Linux VM and supported Dhan Cloud deployment instructions.

Generate exactly main.py, .env, requirements.txt and README.md.

Follow all common SRP AI development requirements.

# PROMPT 02 – RSI Momentum Algo Trading

Build a complete RSI Momentum Algo Trading application for NSE equity using Python and DhanHQ API.

## Strategy Configuration

- Market: NSE equity.
- Instruments: Configurable liquid NIFTY 50 stocks.
- Timeframe: 5 minutes.
- Indicators: RSI 14, EMA 50, ADX 14, ATR 14, Volume SMA 20.

## Entry Rules

BUY:

1. RSI crosses above 55.
2. Price is above EMA 50.
3. ADX is above 20.
4. Current volume exceeds 1.2 × 20-candle average volume.

EXIT:

1. RSI crosses below 45.
2. Close the existing position.

## Stop Loss and Take Profit

- Stop-loss: 1.5 × ATR(14).
- Take-profit: 2 × initial risk.
- Trailing SL: Activate after 1 × initial risk profit.
- Maximum holding time: 12 candles.
- Mandatory exit: 15:15 IST.

Entry window: 09:30–14:45 IST.

## Risk Management

- Risk: 0.5% per trade.
- Maximum positions: 2.
- Daily loss: 1%.

## Implementation

Implement RSI, EMA, ADX and volume calculations, signal generation, Dhan data retrieval, position sizing, order execution, stop-loss and target monitoring, backtesting, paper trading and performance reporting.

Avoid duplicate signals and use completed candles only.

## README

Document the complete prompt, indicator calculations, entry and exit logic, function-by-function code explanation, example trade, P&L calculations, all Indian trading charges, AWS Linux deployment, systemd service setup, supported Dhan Cloud deployment and troubleshooting.

Generate exactly four files: main.py, .env, requirements.txt and README.md.

Follow all common SRP AI development requirements.

# PROMPT 03 – Supertrend Algo Trading

Build a complete Supertrend Algo Trading application for NSE equity using Python and DhanHQ API.

## Strategy Configuration

- Market: NSE equity.
- Instruments: Configurable liquid NSE stocks.
- Timeframe: 5-minute candles.
- Supertrend ATR period: 10.
- Supertrend multiplier: 3.
- EMA: 50.
- ATR: 14.

## Entry Rules

BUY:

1. Supertrend changes from bearish to bullish.
2. Closing price is above EMA 50.

EXIT:

1. Supertrend changes from bullish to bearish.
2. Close existing position.

## Stop Loss and Take Profit

- Initial SL: Supertrend line.
- Maximum initial risk: 1.5 × ATR(14).
- Skip trade if stop distance is invalid or excessive.
- Target: 2 × initial risk.
- Trailing SL: Follow Supertrend line.
- Never widen the stop-loss.
- Exit all intraday positions by 15:15 IST.

Entry: 09:30–14:45 IST.

## Risk Management

- Risk: 0.5%.
- Maximum positions: 2.
- Daily loss limit: 1%.

## Implementation

Implement Supertrend calculations, EMA confirmation, signal detection, ATR-based quantity calculation, dynamic trailing stop, Dhan order management, historical backtesting, paper trading and P&L reporting.

## README

Include the complete development prompt, Supertrend formula, indicator explanation, trade lifecycle, trailing stop example, P&L calculations, code explanation, AWS Linux VM deployment, systemd configuration, supported Dhan Cloud deployment and troubleshooting.

Generate exactly main.py, .env, requirements.txt and README.md.

Follow all common SRP AI development requirements.

# PROMPT 04 – Bollinger Bands Mean Reversion

Build a Bollinger Bands Mean Reversion Algo Trading application for NSE equity using Python and DhanHQ API.

## Strategy Configuration

- Instruments: Configurable liquid NSE stocks.
- Timeframe: 15 minutes.
- Bollinger Bands: Period 20, standard deviation 2.
- RSI: 14.
- ADX: 14.
- ATR: 14.

## Entry Rules

BUY:

1. Previous candle closes below the lower Bollinger Band.
2. Current candle closes back above the lower band.
3. RSI is below 35.
4. ADX is below 20.

EXIT / Optional short signal:

1. Previous candle closes above the upper band.
2. Current candle closes back below the upper band.
3. RSI is above 65.

Short selling must be disabled by default.

## Stop Loss and Take Profit

- Stop-loss: 1.5 × ATR(14).
- Take-profit: Middle Bollinger Band.
- Validate target direction before entry.
- Maximum holding time: 8 candles.
- Intraday exit: 15:15 IST.

Entry: 09:30–14:30 IST.

## Risk Management

- Risk: 0.5%.
- Maximum positions: 2.
- Daily loss limit: 1%.

## Implementation

Implement Bollinger calculations, mean-reversion detection, ADX filtering, quantity calculation, Dhan execution, backtesting, paper trading and complete net P&L reporting.

## README

Explain Bollinger Band formulas, mean-reversion logic, market filtering, exact stop-loss and target calculations, code functions, trade example, P&L, AWS deployment, Dhan Cloud compatibility and troubleshooting.

Save this full prompt in README.md. Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 05 – Opening Range Breakout (ORB)

Build an Opening Range Breakout Algo Trading application for NSE equity using Python and DhanHQ API.

## Strategy Configuration

- Instruments: Configurable NIFTY 50 stocks.
- Timeframe: 5-minute candles.
- Opening range: 09:15–09:30 IST.
- Indicators: VWAP, EMA 20, ATR 14, Volume SMA 20.

## Entry Rules

BUY:

1. Completed candle closes above opening range high.
2. Price is above VWAP.
3. Price is above EMA 20.
4. Volume exceeds 1.5 × average volume.

EXIT / Optional short:

1. Candle closes below opening range low.
2. Price is below VWAP.
3. Volume confirmation exists.

Short selling disabled by default.

## Stop Loss and Take Profit

- SL: Opposite opening range boundary.
- Maximum permitted stop distance: 1.5 × ATR(14).
- Target: 2 × initial risk.
- Maximum trades: 2 per instrument per day.
- Entry: 09:30–14:00 IST.
- Exit: 15:15 IST.

Reject trades where stop distance or target is invalid.

## Risk Management

- Risk: 0.5%.
- Maximum positions: 2.
- Daily loss: 1%.

## Implementation

Implement opening range calculation, VWAP, breakout detection, configurable stock scanning, position sizing, Dhan order execution, backtesting, paper trading and P&L reporting.

Opening range must only be calculated after the complete opening window.

## README

Explain opening range calculations, breakout conditions, stop-loss and target, numerical trade example, code flow, P&L, transaction costs, AWS deployment, Dhan Cloud compatibility and troubleshooting.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 06 – VWAP Pullback Algo Trading

Build a VWAP Pullback Algo Trading application for NSE equity using Python and DhanHQ API.

## Strategy Configuration

- Instruments: Liquid NSE stocks.
- Timeframe: 5-minute candles.
- Indicators: Session VWAP, EMA 20, RSI 14, ATR 14, Volume SMA 20.

## Entry Rules

BUY:

1. Price is above VWAP and EMA 20.
2. Price pulls back towards VWAP or EMA 20.
3. Completed candle closes bullish.
4. RSI is above 50.
5. Volume exceeds 1.2 × average volume.

EXIT / Optional short:

1. Price is below VWAP and EMA 20.
2. Price pulls back towards VWAP or EMA 20.
3. Candle closes bearish.
4. RSI is below 50.

Short selling disabled by default.

## Stop Loss and Take Profit

- SL: 1.5 × ATR(14).
- Target: 2 × initial risk.
- Trailing SL: Optional after 1 × initial risk profit.
- Maximum holding time: 12 candles.
- Mandatory exit: 15:15 IST.

Entry: 09:30–14:45 IST.

## Risk Management

- Risk: 0.5%.
- Maximum positions: 2.
- Daily loss: 1%.

## Implementation

Implement session VWAP, pullback detection, volume confirmation, position sizing, stop-loss and target monitoring, Dhan execution, backtesting and paper trading.

Reset VWAP every trading session.

## README

Explain VWAP calculation, pullback conditions, signal logic, trade example, P&L calculation, function-by-function code explanation, AWS Linux VM setup, systemd and supported Dhan Cloud deployment.

Save the full prompt in README.md. Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 07 – MACD Swing Trading

Build a MACD and Moving Average Swing Trading application for NSE equity delivery using Python and DhanHQ API.

## Strategy Configuration

- Instruments: NIFTY 100 stocks.
- Timeframe: Daily candles.
- Indicators: MACD (12,26,9), EMA 20, SMA 50, RSI 14, ATR 14.

## Entry Rules

BUY:

1. MACD line crosses above signal line.
2. Closing price is above EMA 20.
3. Closing price is above SMA 50.
4. RSI is above 50.

## Exit Rules

- MACD crosses below signal line.
- OR closing price falls below SMA 50.

## Stop Loss and Take Profit

- SL: 2 × ATR(14).
- Target: 3 × initial risk.
- Optional trailing SL after 1.5 × risk profit.
- Maximum holding period: 30 trading sessions.

## Risk Management

- Risk: 0.5% of portfolio capital.
- Maximum positions: 5.
- Use delivery holdings and CNC orders.
- Never hold overnight short equity positions.

## Implementation

Implement daily stock scanning, historical data, indicator calculations, delivery order management, quantity calculation, portfolio management, backtesting and realized/unrealized P&L reporting.

Run scanning after completed daily candles rather than continuously polling.

## README

Explain MACD formula, moving average confirmation, swing trading lifecycle, trade example, P&L calculations, code logic, local installation, AWS Linux VM deployment and supported Dhan Cloud deployment.

Generate exactly four files and save the full prompt in README.md.

Follow all common SRP AI development requirements.

# PROMPT 08 – Donchian Channel Breakout Swing Trading

Build a Donchian Channel Breakout Algo Trading application for NSE equity using Python and DhanHQ API.

## Strategy Configuration

- Instruments: Liquid NIFTY 100 stocks.
- Timeframe: Daily candles.
- Donchian Channel: 20 periods.
- Exit channel: 10 periods.
- EMA: 50.
- ATR: 14.
- Volume SMA: 20.

## Entry Rules

BUY:

1. Daily close breaks above the previous 20-day Donchian high.
2. Price is above EMA 50.
3. Volume exceeds 1.5 × 20-day average volume.

## Exit Rules

- Daily close falls below the previous 10-day Donchian low.

## Stop Loss and Take Profit

- Initial SL: 2 × ATR(14).
- Target: 3 × initial risk.
- Trailing SL: Previous 10-day low.
- Maximum holding period: 40 trading sessions.

## Risk Management

- Risk: 0.5% capital.
- Maximum positions: 5.
- Delivery trading only.
- No overnight short selling.

## Implementation

Implement Donchian calculations, daily scanning, stock selection, quantity calculation, CNC order handling, backtesting, paper trading and portfolio P&L reporting.

## README

Document the complete prompt, Donchian formula, breakout and exit conditions, example trade, code explanation, P&L calculations, AWS deployment, Dhan Cloud compatibility and troubleshooting.

Generate exactly four files.

Follow all common SRP AI development requirements.

## **Part B – Options trading strategies**

7 independent applications

# PROMPT 09 – CE & PE Options Momentum Buying

Build a complete Options Buying Algo Trading application using DhanHQ API.

## Supported Instruments

- NIFTY options.
- BANKNIFTY options.
- Configurable eligible NSE stock options.

Signal timeframe: 5-minute underlying candles.

## Indicators

- EMA 9.
- EMA 21.
- VWAP.
- RSI 14.
- ADX 14.

## Entry Rules

BUY CE:

1. EMA 9 above EMA 21.
2. Underlying price above VWAP.
3. RSI above 55.
4. ADX above 20.

BUY PE:

1. EMA 9 below EMA 21.
2. Underlying price below VWAP.
3. RSI below 45.
4. ADX above 20.

## Contract Selection

- ATM or one-strike ITM.
- Preferred absolute delta: 0.45–0.60.
- Validate bid-ask spread, volume and open interest.
- Dynamically resolve expiry, strike, security ID and lot size.

## Stop Loss and Take Profit

- SL: 25% of actual option entry premium.
- Target: 40% of actual option entry premium.
- Exit on opposite underlying signal.
- Maximum holding time: 12 candles.
- Mandatory exit: 15:15 IST.

## Risk Management

- Risk: 0.5% capital.
- Maximum one directional position per underlying.
- Calculate quantity using premium loss, lot size and actual charges.

## Implementation

Implement option-chain retrieval, contract selection, Greeks validation, premium monitoring, order execution, position reconciliation, backtesting where historical option data is available and paper trading.

Calculate P&L using actual option premium and executed quantity.

## README

Explain CE/PE selection, underlying signal logic, option premium calculations, example trade, P&L, charges, code functions, AWS deployment and supported Dhan Cloud deployment.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 10 – Long Straddle Options Strategy

Build a Long Straddle Options Trading application for NIFTY and eligible NSE stock options using Python and DhanHQ API.

## Strategy Configuration

- Underlying timeframe: 15 minutes.
- Strategy: Buy ATM CE and ATM PE.
- Both legs must have the same underlying, expiry and valid lot quantity.

## Entry Conditions

1. Detect consolidation using ATR(14) and recent candle ranges.
2. Detect subsequent volatility expansion confirmation.
3. Check combined ATM option premium.
4. Enter only if liquidity and estimated expected movement justify the combined premium.

## Stop Loss and Take Profit

- Combined position stop-loss: 25% of initial total debit.
- Combined take-profit: 40% of initial total debit.
- Maximum holding period: 12 completed 15-minute candles.
- Exit all intraday positions by 15:15 IST.

## Execution

- Buy CE and PE.
- Track both fills independently.
- Do not assume both orders fill simultaneously.
- Handle partial fills and rollback safely.

## P&L

Calculate:

- CE gross P&L.
- PE gross P&L.
- Combined gross P&L.
- Total charges.
- Net realized P&L.
- Unrealized P&L.

Use actual executed premium and quantities.

## Implementation

Implement option selection, ATM strike resolution, expiry validation, order management, combined SL/TP, backtesting where historical option data exists and paper trading.

## README

Explain straddle logic, consolidation detection, volatility expansion, two-leg execution, combined P&L example, code functions, AWS Linux VM and supported Dhan Cloud deployment.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 11 – Long Strangle Options Strategy

Build a Long Strangle Options Trading application using Python and DhanHQ API.

## Strategy Configuration

- Underlying: NIFTY, BANKNIFTY and eligible stock options.
- Signal timeframe: 15-minute candles.
- Buy one OTM CE and one OTM PE.
- Same expiry and underlying.
- Preferred absolute delta: 0.25–0.35 for both legs.

## Entry Conditions

1. Detect consolidation using ATR(14).
2. Identify breakout and volatility expansion.
3. Validate option liquidity and bid-ask spread.
4. Validate combined option premium against estimated movement.

## Stop Loss and Take Profit

- Combined position SL: 25% of total initial debit.
- Combined target: 50% of total initial debit.
- Maximum holding time: 12 completed 15-minute candles.
- Mandatory exit: 15:15 IST.

## Execution

- Dynamically select strikes.
- Validate expiry and lot sizes.
- Track both legs separately.
- Handle partial fills.
- Reconcile broker positions after each leg.

## P&L

Calculate individual CE and PE P&L, combined debit, charges, realized and unrealized P&L.

## Implementation

Implement option-chain retrieval, contract selection, entry validation, combined risk management, order execution, backtesting using historical options data and paper trading.

## README

Explain strangle payoff, strike selection, entry and exit conditions, numerical P&L example, code explanation, AWS Linux VM and supported Dhan Cloud deployment.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 12 – Bull Call Spread and Bear Put Spread

Build a Defined-Risk Directional Options Spread Trading application using Python and DhanHQ API.

## Supported Instruments

- NIFTY options.
- BANKNIFTY options.
- Eligible NSE stock options.

Signal timeframe: 15 minutes.

Indicators:

- EMA 20.
- EMA 50.
- RSI 14.
- ADX 14.

## Entry Rules

BULL CALL SPREAD:

1. EMA 20 above EMA 50.
2. RSI above 55.
3. Buy ATM or slightly ITM CE.
4. Sell higher-strike CE.

BEAR PUT SPREAD:

1. EMA 20 below EMA 50.
2. RSI below 45.
3. Buy ATM or slightly ITM PE.
4. Sell lower-strike PE.

## Stop Loss and Take Profit

- Maximum loss: Net debit.
- Maximum profit: Strike width minus net debit.
- SL: 50% of maximum possible loss.
- Target: 50% of maximum possible profit.
- Exit before expiry.

## Execution

- Calculate complete spread payoff before entry.
- Validate all strikes and lot sizes.
- Check margin.
- Track both legs independently.
- Prevent unintended naked option positions.
- Handle partial fills and rejected orders.

## P&L

Calculate debit, closing value, leg-wise P&L, gross spread P&L, charges and net P&L.

## Implementation

Implement signal generation, option-chain retrieval, multi-leg execution, spread monitoring, backtesting and paper trading.

## README

Explain both spreads, payoff formulas, example calculations, code logic, P&L, AWS deployment, supported Dhan Cloud deployment and troubleshooting.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 13 – Bull Put Spread and Bear Call Spread

Build a Defined-Risk Credit Spread Algo Trading application for Indian options using Python and DhanHQ API.

## Supported Instruments

- NIFTY.
- BANKNIFTY.
- Eligible NSE stock options.

Underlying timeframe: 15 minutes.

Indicators:

- EMA 20.
- EMA 50.
- RSI 14.
- ADX 14.

## Entry Rules

BULL PUT SPREAD:

1. Price above EMA 20 and EMA 50.
2. RSI above 55.
3. Sell OTM PE.
4. Buy a lower-strike PE for protection.

BEAR CALL SPREAD:

1. Price below EMA 20 and EMA 50.
2. RSI below 45.
3. Sell OTM CE.
4. Buy a higher-strike CE for protection.

Short-leg delta: Approximately 0.15–0.25.

## Stop Loss and Take Profit

- Calculate maximum spread loss before entry.
- SL: Exit at 1.5 × initial net credit loss, subject to maximum defined loss.
- Target: Capture 50% of initial net credit.
- Exit before expiry.

## Execution

Implement strike selection, Greeks, spread payoff, margin checks, order sequencing, partial-fill recovery and broker position reconciliation.

Never execute naked option selling.

## P&L

Calculate credit received, closing debit, individual leg P&L, charges and net P&L.

## README

Explain spread construction, payoff calculations, numerical example, risk limits, code explanation, AWS Linux VM and supported Dhan Cloud deployment.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 14 – Iron Condor Options Strategy

Build a Defined-Risk Iron Condor Algo Trading application for NIFTY options using Python and DhanHQ API.

## Strategy Configuration

- Underlying: NIFTY.
- Timeframe: 15-minute candles.
- Indicators:
  - ADX 14.
  - ATR 14.
  - Historical ATM implied volatility.
  - IV percentile.

## Entry Conditions

1. ADX below 20.
2. IV percentile above 40 using historical IV observations.
3. Market is range-bound.
4. Option liquidity is sufficient.

## Structure

- Sell OTM CE.
- Buy farther OTM CE.
- Sell OTM PE.
- Buy farther OTM PE.
- Short-leg delta: 0.15–0.20.
- All legs must have matching expiry.

## Stop Loss and Take Profit

- Maximum loss: Calculate from complete four-leg payoff.
- Stop-loss: 1.5 × initial net credit loss, subject to defined maximum loss.
- Target: 50% of initial net credit.
- Exit before expiry.

## Execution

- Calculate maximum profit and maximum loss.
- Validate margin and liquidity.
- Execute all legs safely.
- Handle partial fills.
- Never leave an unintended naked short position.

## P&L

Calculate each leg separately, combined credit, closing debit, brokerage, statutory charges and net P&L.

## Implementation

Implement option-chain processing, Greeks, payoff calculation, margin checks, four-leg execution, backtesting where historical options data is available and paper trading.

## README

Explain Iron Condor construction, market filters, payoff diagrams or tables, P&L example, code explanation, AWS deployment, Dhan Cloud compatibility and troubleshooting.

Generate exactly four files.

Follow all common SRP AI development requirements.

# PROMPT 15 – Options Chain and Open Interest Trading

Build a Rule-Based Options Chain and Open Interest Trading application using Python and DhanHQ API.

Do not use machine learning or predictive AI models.

## Supported Instruments

- NIFTY options.
- BANKNIFTY options.
- Configurable eligible NSE stock options.

Underlying timeframe: 5 minutes.

## Indicators and Option Chain Data

- Call Open Interest.
- Put Open Interest.
- Change in Call OI.
- Change in Put OI.
- Put-Call Ratio (PCR).
- Call volume.
- Put volume.
- ATM IV.
- Option delta.
- Underlying VWAP.
- EMA 20.

## Entry Rules

BULLISH CE:

1. Underlying above VWAP.
2. Underlying above EMA 20.
3. PCR rises across three consecutive valid snapshots.
4. Put OI increases relative to Call OI.
5. Underlying confirms bullish momentum.

BEARISH PE:

1. Underlying below VWAP.
2. Underlying below EMA 20.
3. PCR falls across three consecutive valid snapshots.
4. Call OI increases relative to Put OI.
5. Underlying confirms bearish momentum.

Avoid conflicting or stale signals.

## Contract Selection

- ATM or one-strike ITM.
- Validate expiry, lot size, liquidity, delta and bid-ask spread.

## Stop Loss and Take Profit

- Stop-loss: 25% of entry premium.
- Target: 40% of entry premium.
- Exit on opposite underlying signal.
- Maximum holding: 12 candles.
- Mandatory exit: 15:15 IST.

## Implementation

Implement option-chain retrieval, OI comparison, PCR calculations, snapshot management, signal generation, contract selection, premium monitoring, Dhan order execution, backtesting only with genuine historical snapshots, paper trading and P&L reporting.

Never fabricate historical option-chain data.

## README

Explain option-chain terminology, PCR formula, OI interpretation, entry and exit rules, example trade, code functions, P&L, AWS Linux VM deployment, supported Dhan Cloud deployment and troubleshooting.

Generate exactly four files.

Follow all common SRP AI development requirements.

## **Final verification checklist for Copilot**

Every application must be checked against these requirements before accepting the generated code.

| Requirement             | Expected                |
| ----------------------- | ----------------------- |
| Market                  | Stocks and options only |
| Futures                 | Not included            |
| Machine learning        | Not included            |
| Python files            | One: `main.py`          |
| Configuration           | `.env`                  |
| Dependencies            | `requirements.txt`      |
| Documentation           | `README.md`             |
| Backtesting             | Yes                     |
| Paper trading           | Yes                     |
| Live trading            | Explicit confirmation   |
| Stop-loss               | Mandatory               |
| Take-profit             | Mandatory               |
| Net P&L                 | Mandatory               |
| AWS Linux instructions  | Mandatory               |
| Dhan Cloud instructions | Verify actual support   |
| Memory optimization     | 1 GB RAM target         |

**My recommendation:** Develop strategy 01 first and validate the entire Dhan integration, backtesting, order reconciliation and exit engine. Reuse the same engineering patterns for the remaining 14 applications. Keep all strategies in paper mode until their protective exits and restart recovery have been tested thoroughly.