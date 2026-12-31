# MASTER COMMON PROMPT – SRP AI RULE-BASED ALGO TRADING APPLICATIONS

Act as a senior Python algorithmic trading developer, quantitative strategy developer and DhanHQ API integration specialist.

Build a complete, independent, configurable, rule-based algorithmic trading application for the Indian stock market using Python and the DhanHQ API.

The strategy-specific requirements will be provided separately. Follow those strategy rules exactly while applying every common requirement in this prompt.

## REQUIREMENT PRECEDENCE AND CONFLICT HANDLING

The strategy-specific prompt defines the strategy's actual instruments, indicators, entry rules, exit rules, timeframes and strategy-specific limits. This master prompt defines the shared engineering, configuration, risk, broker-safety and documentation requirements.

If a strategy-specific rule conflicts with a shared safety requirement, follow the safer shared safety requirement. If two strategy rules conflict or a required value is missing, do not guess: identify the conflict and ask for clarification or implement a clearly documented safe disablement. Do not add strategy signals, filters or trade types that the strategy-specific prompt did not request.

Do not simplify, skip or ignore any requirement.

---

# 1. MARKET AND TRADING SCOPE

Support only:

- NSE equity stocks.
- NSE stock options.
- NIFTY index options.
- BANKNIFTY index options.

The strategy-specific prompt is the authority for which of these instrument classes a particular application may trade. Do not enable an instrument class merely because it appears in this common prompt.

Strict restrictions:

- Do not implement futures trading.
- Do not implement cryptocurrency trading.
- Do not use machine learning.
- Do not use deep learning.
- Do not use LLMs or generative AI.
- Do not use predictive AI models.
- Use deterministic technical indicators, price action, volume, market data and predefined mathematical trading rules only.

The strategy-specific prompt will define the instruments and trading logic.

# 2. DHANHQ AGENT SKILL INTEGRATION

Before writing code, inspect the installed DhanHQ Agent Skill.

Skill location:

`.agents/skills/dhanhq/SKILL.md`

Mandatory instructions:

1. Read the complete SKILL.md file.
2. Read relevant reference documents.
3. Inspect relevant examples.
4. Record which documented SDK version and reference material the implementation relies on.
4. Understand the supported SDK methods.
5. Verify authentication and access-token handling.
6. Verify historical candle retrieval.
7. Verify live market data retrieval.
8. Verify instrument identification and security IDs.
9. Verify order placement and order modification.
10. Verify order status and trade-book retrieval.
11. Verify position and fund retrieval.
12. Verify supported product types and order types.

Use only documented and verified DhanHQ SDK methods.

Never invent API endpoints, SDK functions, order types, parameters or broker features.

If a required feature is unavailable, explain the limitation and implement a safe alternative where possible.

The DhanHQ skill is only a development-time reference. The generated application must run independently without requiring the skill directory.

# 3. EXACTLY FOUR DELIVERABLE FILES

Create exactly these four deliverable files in the current project directory:

**1. main.py**
- Complete application.
- All strategy logic.
- All configuration loading.
- All indicators and calculations.
- Backtesting engine.
- Paper trading engine.
- Live trading engine.
- DhanHQ integration.
- Risk management.
- Order management.
- Logging and monitoring.

**2. .env**
- All configurable application parameters.
- Dhan credentials, supplied securely by the user.
- Trading mode.
- Capital and risk settings.
- Strategy parameters.
- Instrument settings, including user-selected stock symbols or option underlyings.
- Execution settings.

Never print, log, commit, expose or include actual credentials in README examples. Use placeholder values in documentation. Add `.env` to `.gitignore` guidance, but do not create a fifth file; the user must configure Git to ignore `.env` or exclude it before committing. If the four-file constraint prevents a `.gitignore`, explicitly warn the user not to commit `.env`.

**3. requirements.txt**
- Only necessary Python dependencies.
- Keep dependencies lightweight.
- Avoid unnecessary libraries.

**4. README.md**
- Complete documentation.
- Complete strategy-specific prompt.
- Installation instructions.
- Configuration reference.
- Strategy explanation.
- Backtesting instructions.
- Paper trading instructions.
- Live trading instructions.
- AWS deployment instructions.
- Troubleshooting.

Do not create any additional source, configuration, test or script files or folders. Runtime-generated logs or state must not be silently added to the project root. If persistence is required, make its path configurable and explain that the application will create runtime data only when started; do not confuse runtime artifacts with the four deliverable files. If the execution environment cannot safely persist state without an additional file, explain the trade-off and fail safely rather than violating the deliverable constraint.

Do not create a GitHub repository or assume a repository name.

# 4. FULLY CONFIGURABLE APPLICATION

Everything that can reasonably be configured must be controlled through `.env`.

Do not hardcode strategy parameters in main.py.

The user must be able to change settings without modifying Python source code.

## A. Trading mode

```env
TRADING_MODE=PAPER
```

PAPER is the safe default. The application must not silently change the configured mode. BACKTEST and PAPER must never call broker order-placement or order-modification methods.

Supported values:

- BACKTEST
- PAPER
- LIVE

PAPER must be the default mode.

## B. Capital and risk

```env
INITIAL_CAPITAL=100000
RISK_PER_TRADE=0.5
MAX_DAILY_LOSS_PERCENT=1.0
MAX_OPEN_POSITIONS=2
MAX_CONSECUTIVE_LOSSES=3
MAX_TRADES_PER_DAY=5
```

These are illustrative defaults, not recommendations or mandatory values for every strategy. Validate that percentages, quantities and limits are within sensible ranges. Clarify whether risk percentages are based on initial capital, current equity or available trading capital; use one consistent, documented basis.

For multi-leg option positions, count the complete strategy structure as one position for strategy-level position limits while separately tracking each broker leg and its actual filled quantity.

## C. Instrument configuration

Instrument selection must be configurable in `.env`; the user must not need to edit `main.py` just to change a stock symbol, options underlying, expiry preference or strike-selection preference.

Support only the instrument classes allowed by the strategy-specific prompt. Provide relevant settings such as:

```env
# Equity strategies (use only when applicable)
INSTRUMENT_TYPE=EQUITY
STOCK_WATCHLIST=RELIANCE,HDFCBANK,ICICIBANK,INFY,TCS
WATCHLIST_TYPE=CUSTOM
# CUSTOM, NIFTY50, NIFTY100

# Options strategies (use only when applicable)
OPTIONS_UNDERLYING=NIFTY,BANKNIFTY
STOCK_OPTIONS_WATCHLIST=RELIANCE,HDFCBANK
OPTION_TYPE=BOTH
# CE, PE, BOTH
STRIKE_SELECTION=ATM
# ATM, ITM, OTM
STRIKE_DISTANCE=0
EXPIRY_TYPE=WEEKLY
# WEEKLY, MONTHLY, SPECIFIC
SPECIFIC_EXPIRY=
DELTA_FILTER_ENABLED=NO
MIN_DELTA=0.25
MAX_DELTA=0.60
MIN_VOLUME=1000
MIN_OPEN_INTEREST=5000
MAX_BID_ASK_SPREAD_PERCENT=2.0

# Selection policy
INSTRUMENT_SELECTION_MODE=MANUAL
# MANUAL or AUTO; MANUAL must be the default
MAX_INSTRUMENTS_TO_SCAN=20
```

These are illustrative settings, not universal broker-valid values. Include only the variables relevant to the particular strategy in that application's `.env`; document every included variable and its accepted values.

Validate every selected instrument against current, verified Dhan instrument data before requesting market data or placing an order. Resolve the current security ID, exchange segment, instrument type, expiry, strike, option type, lot size and tick size from verified instrument data. Never hardcode or guess security IDs, lot sizes, strikes, expiry dates or symbol formats.

For AUTO selection, scan only the configured eligible universe, apply the strategy's filters, and display the selected instruments before trading. Never silently expand the universe or select instruments outside the user's configured scope. MANUAL selection is the default.

For options strategies, validate expiry, tradability, liquidity, bid-ask spread, volume, open interest, premium and available margin. Use delta only if a genuine, current and documented data source provides it reliably; otherwise disable delta filtering and state that limitation. Do not infer delta from unavailable data.

For multi-leg strategies, derive all legs from the same configured underlying and the expiry relationship required by the strategy. Validate every leg before entry. Do not assume that all legs can be filled atomically.

## D. Strategy configuration

All relevant strategy parameters must be configurable, including:

- Candle timeframe.
- Indicator periods.
- Indicator thresholds.
- Entry conditions.
- Exit conditions.
- Stop-loss.
- Target.
- Risk-reward ratio.
- ATR multiplier.
- Trailing stop-loss.
- Maximum holding period.
- Trading hours.
- Maximum trades.
- Watchlist.
- Position limits.

The strategy-specific prompt defines which settings apply.

# 5. THREE INDEPENDENT EXECUTION MODES

Implement three clearly separated execution modes using the same strategy logic.

## A. BACKTEST MODE

Purpose: Test strategy performance using historical market data.

Required configuration:

- Historical start date.
- Historical end date.
- Initial capital.
- Instruments.
- Candle timeframe.
- Strategy parameters.
- Position sizing.
- Risk settings.
- Brokerage assumptions.
- Statutory charges.
- Slippage assumptions.

Requirements:

1. Retrieve genuine historical data using documented methods or supported historical data sources.
2. Use completed candles.
3. Avoid look-ahead bias.
4. Do not use future candle information to generate earlier signals.
5. Apply the exact strategy rules.
6. Simulate realistic order execution.
7. Account for slippage and transaction costs.
8. Record every entry and exit.
9. Calculate realized and unrealized P&L.
10. Generate detailed performance statistics.

Report:

- Initial capital.
- Final capital.
- Total trades.
- Winning trades.
- Losing trades.
- Win rate.
- Gross profit.
- Gross loss.
- Gross P&L.
- Trading charges.
- Net P&L.
- Maximum drawdown.
- Profit factor.
- Average profit.
- Average loss.
- Risk-reward ratio.
- Maximum consecutive losses.
- Total trading costs.

Never claim profitability without actual backtest results.

Do not fabricate historical data.

For options, do not generate fake historical option prices, implied volatility or options-chain snapshots. Clearly report when reliable historical data is unavailable.

## B. PAPER TRADING MODE

Purpose: Run the strategy using market data without placing real orders.

Requirements:

1. Use live market data from Dhan where supported.
2. Generate signals using the actual strategy rules.
3. Simulate order execution.
4. Maintain virtual capital.
5. Maintain virtual positions.
6. Simulate order fills and partial fills where appropriate.
7. Apply configurable slippage.
8. Apply estimated brokerage and statutory charges.
9. Calculate realized and unrealized P&L.
10. Save sufficient state to recover paper positions after restart.

Never place real broker orders in PAPER mode.

Provide a clear startup message showing:

`PAPER MODE - NO REAL ORDERS WILL BE PLACED`

## C. LIVE TRADING MODE

Purpose: Execute actual orders through the DhanHQ API.

Require both settings:

```env
TRADING_MODE=LIVE
LIVE_TRADING_CONFIRMATION=YES
```

If either setting is missing or invalid, block live order placement.

Requirements:

1. Verify Dhan authentication.
2. Verify account connectivity.
3. Verify available funds.
4. Verify available margin.
5. Verify instrument specifications.
6. Verify quantity and lot size.
7. Verify market session.
8. Verify trading risk limits.
9. Verify existing positions.
10. Verify open orders.
11. Submit the order using supported DhanHQ methods.
12. Confirm actual order status.
13. Confirm executed quantity and average execution price.
14. Manage stop-loss and target.
15. Reconcile broker positions with application state.

Never switch to LIVE automatically.

Never submit a real order during backtesting or paper trading.

# 6. COMMON RISK MANAGEMENT ENGINE

Build a centralized risk management component inside main.py.

Default configuration:

- Risk per trade: 0.5% of capital.
- Maximum daily loss: 1%.
- Maximum open positions: 2.
- Maximum consecutive losses: 3.
- Maximum trades per day: 5.

All settings must be configurable.

Requirements:

1. Calculate position size using actual stop-loss risk.
2. Consider available funds and margin.
3. Validate minimum quantity and lot size.
4. Reject trades exceeding the risk budget.
5. Reject trades when available capital is insufficient.
6. Reject new trades after the daily loss limit.
7. Stop new entries after the maximum consecutive losses.
8. Prevent duplicate entries.
9. Track exposure across open positions.
10. Never increase the original risk by widening a stop-loss.

Every trade must have a valid stop-loss and exit plan before entry.

For options:

- Use actual premium and contract lot size.
- Validate contract expiry and specifications.
- Include premium and transaction costs in risk calculations.

For multi-leg options spreads:

- Calculate maximum defined loss using the entire spread.
- Consider the combined payoff and margin.
- Never evaluate one leg as if it were an independent unlimited-risk position.
- Never intentionally leave a naked short option.

# 7. STOP-LOSS AND TARGET MANAGEMENT

Implement strategy-specific stop-loss and target calculations.

Support:

- Fixed percentage stop-loss.
- ATR-based stop-loss.
- Indicator-based stop-loss.
- Fixed reward-risk target.
- Premium-based option stop-loss.
- Combined-debit stop-loss for long spreads and multi-leg buying strategies.
- Defined-risk spread exit calculations.
- Trailing stop-loss.

Requirements:

1. Store the original stop-loss.
2. Never widen the stop-loss.
3. Update trailing stops only according to the strategy rules.
4. Verify broker-supported protective order types.
5. Monitor actual order execution.
6. Do not assume a triggered stop-loss has been filled.
7. Handle gaps and slippage.
8. Apply emergency exit rules where required.

# 8. ORDER MANAGEMENT AND BROKER SAFETY

Implement robust order management.

Handle:

- Successful order placement.
- Order rejection.
- Partial fills.
- Pending orders.
- Cancelled orders.
- Modified orders.
- Network timeouts.
- API failures.
- Rate limits.
- Invalid instruments.
- Insufficient funds.
- Market closure.
- Duplicate order requests.
- Application restart.

Important:

If an order submission times out, do not blindly submit it again.

First check the broker order book and positions to establish whether the original order was accepted.

Use actual executed quantities and prices.

Maintain consistency between:

- Application positions.
- Dhan broker positions.
- Open orders.
- Executed trades.

Implement safe startup reconciliation.

For multi-leg options, define an emergency recovery procedure for partial fills or failed legs.

# 9. P&L AND TRADING CHARGES

Calculate P&L using actual executed prices and quantities.

Track separately:

- Gross realized P&L.
- Gross unrealized P&L.
- Net realized P&L.
- Estimated charges.
- Actual charges when available.
- Slippage.

Include applicable charges:

- Brokerage.
- Securities Transaction Tax (STT).
- Exchange transaction charges.
- GST.
- Stamp duty.
- Other applicable charges.

Requirements:

1. Make charge assumptions configurable.
2. Apply appropriate charge calculations to the relevant market and product.
3. Distinguish estimated charges from actual broker contract-note charges.
4. Do not hardcode outdated statutory rates.
5. Handle partial fills correctly.
6. Include charges in backtesting and paper trading estimates.
7. Use actual execution prices in live trading reports.

# 10. INDICATOR AND MARKET DATA ENGINE

Implement indicators efficiently using lightweight dependencies.

Possible indicators, depending on the selected strategy:

- EMA.
- SMA.
- RSI.
- MACD.
- Bollinger Bands.
- Supertrend.
- ATR.
- ADX.
- VWAP.
- Donchian Channels.
- Volume averages.
- Put-call ratio.
- Open interest changes.
- Implied volatility.

Requirements:

1. Use completed candles for signal generation.
2. Avoid look-ahead bias.
3. Handle missing and invalid market data.
4. Validate candle timestamps.
5. Handle market holidays and trading sessions.
6. Avoid duplicate candles.
7. Avoid unnecessary historical downloads.
8. Maintain a small rolling candle buffer.
9. Calculate indicators efficiently.
10. Use genuine broker-supported data.

For options-chain strategies, verify that the required data is available before implementation. Never fabricate OI, IV, delta or historical option-chain information.

Treat the underlying's candles and the option contract's quote/candle data as distinct datasets. Do not use an underlying price as a substitute for an option premium. Do not assume that historical option-chain snapshots, historical option premiums, Greeks or intraday OI history are available through DhanHQ. Verify each required dataset and its granularity. If a required dataset is unavailable, clearly identify the unavailable feature and do not present an incomplete or proxy-based test as a valid strategy backtest.

# 11. CONFIGURATION VALIDATION

At application startup:

1. Load `.env`.
2. Validate all required parameters.
3. Validate numeric ranges.
4. Validate indicator settings.
5. Validate trading mode.
6. Validate instruments.
7. Validate capital and risk limits.
8. Validate Dhan credentials when broker connectivity is required.
9. Validate the LIVE confirmation setting.
10. Display a configuration summary.

Never display API access tokens or sensitive credentials.

Stop safely when a critical setting is invalid.

# 12. LOGGING AND MONITORING

Use Python logging. Support console logging by default and optional bounded rotating-file logging at a configurable runtime path outside the four deliverable files. Do not create log files during code generation or validation.

Log:

- Application startup.
- Trading mode.
- Selected instruments.
- Market data retrieval.
- Indicator calculations.
- Strategy signals.
- Entry and exit decisions.
- Order requests.
- Order responses.
- Executed prices and quantities.
- Stop-loss and target changes.
- P&L.
- Trading charges.
- Errors.
- Recovery operations.
- Shutdown.

Requirements:

- Do not log credentials.
- Keep logs bounded when file logging is enabled.
- Configure log levels.
- Make the log destination configurable; do not write logs into `.env` or overwrite source files.
- Provide clear error messages.
- Use graceful shutdown on SIGINT and SIGTERM.

# 13. LOW-MEMORY ARCHITECTURE

The application must run on a small AWS Linux VM with approximately 1 GB RAM.

Target memory usage below 500–600 MB wherever practical.

Requirements:

- Python 3.10 or newer.
- Single-process architecture.
- No multiprocessing.
- No heavy frameworks.
- No ML dependencies.
- No unnecessary libraries.
- Small rolling candle buffers.
- Efficient indicator calculations.
- Minimal API polling.
- Configurable polling interval.
- Reuse market data when possible.
- Bounded logs.
- Graceful shutdown.
- Avoid memory leaks.

Use lightweight dependencies such as:

- DhanHQ SDK.
- python-dotenv.
- pandas only when necessary.
- numpy only when necessary.

Do not install large packages without a clear technical requirement.

# 14. APPLICATION CODE QUALITY

All application code must be inside main.py.

Use clean, modular functions and classes within the same file.

Separate logical responsibilities:

- Configuration loading.
- Configuration validation.
- Dhan authentication.
- Instrument selection.
- Market data retrieval.
- Indicator calculation.
- Strategy signal generation.
- Risk management.
- Position sizing.
- Order execution.
- Paper execution.
- Backtesting.
- Position management.
- P&L calculation.
- Trading cost calculation.
- Logging.
- Recovery.
- Main application loop.

Requirements:

1. Use type hints where practical.
2. Add useful docstrings.
3. Handle exceptions.
4. Avoid duplicated code.
5. Avoid unnecessary API calls.
6. Do not leave TODOs.
7. Do not leave pseudocode.
8. Do not leave incomplete functions.
9. Do not use mock trading logic in LIVE mode.
10. Keep all strategy parameters configurable.

# 15. README.MD DOCUMENTATION

README.md must be a complete technical guide.

Include:

## A. Project Overview
- Strategy purpose.
- Market scope.
- Trading style.
- Timeframe.
- Supported modes.

## B. Complete Prompts
Save:
- This complete master common prompt.
- The complete strategy-specific prompt used to generate the application.

## C. Strategy Explanation
- Indicator explanations.
- Mathematical formulas.
- Entry rules.
- Exit rules.
- Stop-loss calculations.
- Target calculations.
- Position sizing.

## D. Example Trade
Provide a realistic worked example including:

- Instrument.
- Timeframe.
- Entry price.
- Exit price.
- Stop-loss.
- Target.
- Quantity.
- Gross P&L.
- Estimated trading charges.
- Slippage.
- Net P&L.

Clearly label hypothetical examples as illustrative.

## E. Function-by-Function Code Explanation
Explain every major function and the application execution flow.

## F. Configuration Reference
Explain every `.env` variable, including:

- Meaning.
- Default value.
- Allowed values.
- Valid ranges.
- Example settings.

Provide separate configuration examples for BACKTEST, PAPER and LIVE.

## G. Backtesting Guide
Explain:

- Historical data requirements.
- How to run a backtest.
- How to interpret results.
- Limitations.
- How to avoid look-ahead bias.
- How transaction costs are applied.

## H. Paper Trading Guide
Explain how to run the strategy with live market data and virtual execution.

## I. Live Trading Guide
Explain credentials, risk controls, LIVE confirmation and order monitoring.

Clearly warn that live trading involves financial risk.

## J. AWS Linux VM Deployment Guide

Explain deployment from a completely fresh Linux VM.

Include:

1. Create an appropriate small Linux VM.
2. Connect using SSH.
3. Install system dependencies.
4. Install Python 3.10 or newer.
5. Upload the four required files.
6. Create a Python virtual environment.
7. Activate the environment.
8. Install requirements.
9. Configure `.env` securely.
10. Run configuration validation.
11. Run a backtest.
12. Run PAPER mode.
13. Enable LIVE mode only after validation.
14. Configure systemd.
15. Start the application.
16. Stop the application.
17. Restart the application.
18. View logs.
19. Check service status.
20. Monitor CPU and RAM.
21. Update the application.
22. Recover safely after a VM restart.

Use actual commands and explain each step.

## K. Dhan Cloud Verification

Do not assume Dhan Cloud supports arbitrary Python applications or custom deployment.

Verify currently documented capabilities.

If custom Python application deployment is unsupported, clearly state this and provide AWS Linux VM deployment as the practical alternative.

Never invent cloud-console features, SSH access or deployment functionality.

## L. Troubleshooting

Include solutions for:

- Authentication errors.
- Expired access tokens.
- API failures.
- Invalid security IDs.
- Missing candles.
- Insufficient funds.
- Order rejection.
- Partial fills.
- Duplicate orders.
- Incorrect positions.
- Application restart.
- Dependency installation.
- Memory problems.

# 16. MARKET SESSION, TIMEZONE AND DATA INTEGRITY

Use Asia/Kolkata (IST) consistently for Indian market-session rules and display. Store and compare timestamps consistently, convert explicitly where needed, and handle daylight-independent IST session boundaries, weekends, exchange holidays, special sessions and broker data timestamps.

Do not assume a candle is complete merely because it has arrived. Determine candle completion from its timestamp and configured timeframe. Prevent duplicate signal processing for the same completed candle. For daily strategies, use only completed daily candles and ensure that the current session's incomplete candle is excluded where the strategy requires prior-session values.

Before trading, validate market-data freshness. Stop new entries when data is stale, missing, out of order, duplicated or inconsistent. Do not reuse stale prices for live order decisions. Make the maximum permitted data age configurable and document its units and default.

# 17. LIVE-TRADING SAFETY AND OPERATIONAL LIMITS

In addition to the safeguards above:

1. Require an explicit startup confirmation in the terminal for LIVE mode, in addition to `TRADING_MODE=LIVE` and `LIVE_TRADING_CONFIRMATION=YES`. Do not make LIVE the default.
2. Display the account/environment identity, strategy name, selected instruments, product type, risk limits and order settings before enabling live execution. Never display credentials.
3. Provide a configurable kill switch that blocks new entries immediately. Define how open positions are managed when the kill switch is activated; do not assume that blocking entries automatically closes positions.
4. Do not place orders outside configured trading hours unless a strategy-specific rule explicitly requires it and the broker supports it.
5. Use broker-confirmed order IDs, order status, trade book and positions as the source of truth for live execution.
6. Use idempotency/reconciliation logic to prevent duplicate orders after timeouts, restarts or uncertain responses. Never blindly retry an uncertain order.
7. Enforce a maximum order value/quantity and maximum strategy exposure configurable in `.env`.
8. Do not assume an order acknowledgement means execution. Manage only confirmed filled quantities and prices.
9. For protective exits, verify the actual order state and remaining open quantity. If a protective order cannot be placed or verified, stop new entries and invoke the documented safe recovery procedure.
10. Never promise that stop-loss orders guarantee a maximum loss; gaps, liquidity and slippage can cause worse execution.

# 18. ENVIRONMENT FILE, CREDENTIALS AND DEPLOYMENT SAFETY

The `.env` file is local configuration and must never be committed with real credentials. Use placeholder values in examples. Do not print tokens in startup summaries, exceptions or logs. Do not ask the user to paste credentials into chat or README.

Use only authentication and token-refresh procedures explicitly documented by DhanHQ. Do not invent a refresh flow or assume tokens are permanent. If the user must manually renew a token, document that limitation and fail safely when authentication expires.

The application must clearly distinguish:
- Configuration values supplied by the user.
- Values discovered from verified Dhan instrument data.
- Live broker account values.
- Estimates used for backtesting or paper trading.

Do not silently substitute one category for another.

# 19. TESTING AND ACCEPTANCE CHECKLIST

Perform offline/static checks that do not place orders. Where broker credentials or market data are unavailable, state exactly which checks could not be performed. Do not claim live API integration, backtest validity or execution testing unless it was actually performed.

At minimum, review:
- Syntax and imports.
- Missing or invalid environment variables.
- Strategy signal calculations against hand-worked examples.
- Completed-candle handling and no look-ahead bias.
- Position sizing and risk-limit edge cases.
- Trading-charge calculations and assumptions.
- Instrument validation and invalid-symbol handling.
- Duplicate-signal and duplicate-order protection.
- Order timeout reconciliation.
- Partial-fill and multi-leg recovery.
- Restart reconciliation.
- PAPER/BACKTEST isolation from real order methods.
- LIVE confirmation and kill-switch behavior.
- Data staleness and market-session handling.

For BACKTEST and PAPER, prove by code-path review that real order-placement methods cannot be called. If a test cannot be run because a required dependency, credential, broker permission or dataset is missing, report it as NOT TESTED rather than PASS.

# 20. DEVELOPMENT WORKFLOW

Follow this sequence.

## Phase 1: Understand
- Read the DhanHQ skill.
- Read the strategy-specific prompt.
- Identify all required APIs.
- Identify data limitations, especially historical option data and Greeks.
- Identify the instruments and configurable `.env` variables required by this strategy.
- Explain the planned implementation and any unsupported requirements before coding.

## Phase 2: Design
- Plan configuration.
- Plan strategy calculations.
- Plan risk management.
- Plan order management.
- Plan three execution modes.

## Phase 3: Implement
- Create exactly four files.
- Implement complete strategy logic.
- Implement BACKTEST, PAPER and LIVE.
- Implement configuration validation.
- Implement order safety.
- Implement logging and recovery.

## Phase 4: Review
Review the complete application.

Check:

- All imports.
- All functions.
- All configuration parameters.
- All DhanHQ SDK calls.
- Indicator calculations.
- Entry and exit logic.
- Position sizing.
- Risk limits.
- P&L and charges.
- Order handling.
- Restart recovery.
- LIVE safeguards.
- Memory consumption.

## Phase 5: Validate
Run syntax checks and safe validation.

Do not place live orders during testing.

Verify that:

- BACKTEST never places broker orders.
- PAPER never places real orders.
- LIVE requires explicit confirmation.
- Risk limits are enforced.
- Duplicate orders are prevented.
- Uncertain order submissions are reconciled before retrying.

Finally, show:

1. The four generated files.
2. What each file contains.
3. Installation commands.
4. Backtest command.
5. Paper trading command.
6. Live trading command and safety requirements.

# FINAL INSTRUCTION

Build a complete working application based on the separate strategy-specific prompt.

The common requirements in this master prompt are mandatory for every application.

Do not silently omit requirements.

Do not invent DhanHQ functionality.

Do not claim that the application has been tested against live trading unless it actually has been.

Prioritize capital protection, correct calculations, execution safety, configuration flexibility, low memory consumption and maintainable code.
