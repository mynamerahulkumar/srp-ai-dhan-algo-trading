# SRP AI – Dhan Algo Trading with AI

**Learn AI-powered algorithmic trading using DhanHQ Agent Skills, Cursor IDE, and Python.**

This repository teaches students how to use AI coding agents to build algorithmic trading applications using DhanHQ APIs.

## 🚀 What You Will Learn

- Install DhanHQ Agent Skills in Cursor IDE.
- Understand how AI coding agents use skills.
- Connect Python applications with DhanHQ APIs.
- Fetch historical stock market data.
- Calculate technical indicators.
- Generate algorithmic trading signals.
- Build AI-powered trading applications.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Cursor IDE | AI-powered coding |
| DhanHQ Agent Skills | Dhan API knowledge for AI agents |
| Python | Trading application development |
| DhanHQ Python SDK | Broker API integration |
| Pandas | Market data analysis |
| NumPy | Numerical calculations |

---

# 1. Prerequisites

Install the following software:

1. [Cursor IDE](https://www.cursor.com/)
2. [Python](https://www.python.org/)
3. [Node.js](https://nodejs.org/)
4. [Git](https://git-scm.com/)
5. Dhan trading account

You also need Dhan API credentials for authenticated market data access.

Official documentation: https://dhanhq.co/docs/v2/

# 2. Create Your Project

Open your terminal and execute:

```bash
mkdir srp-ai-dhan-algo-trading
cd srp-ai-dhan-algo-trading
```

Open this folder in Cursor IDE.

# 3. Install DhanHQ Agent Skills

Open Cursor:

`Terminal → New Terminal`

Execute:

```bash
npx skills add dhan-oss/dhanhq-skills --skill dhanhq
```

Follow the installation instructions and select Cursor as the target agent if prompted.

The skill provides DhanHQ API instructions, Python examples, reusable scripts, and reference documentation.

## Verify Installation

Check the installed skill directory:

```bash
ls .agents/skills/dhanhq/
```

If your installer places the skill under `.cursor/skills/dhanhq/`, check that location instead.

You should find:

```text
dhanhq/
├── SKILL.md
├── references/
├── scripts/
└── examples/
```

# 4. Understand How DhanHQ Skills Work

Open Cursor Agent Chat.

Enter this prompt:

```text
Read the installed DhanHQ Agent Skill.

Explain:
1. What is DhanHQ Agent Skills?
2. What APIs are supported?
3. What Python examples are available?
4. How can I fetch historical market data?
5. How can I build an algo trading application?

Do not execute any live trading operation.
```

Cursor will use the installed skill documentation to help answer your questions and generate DhanHQ-compatible code.

**Important:** Agent Skills provide knowledge and reusable code patterns. They do not automatically connect your Dhan account. Your application still needs API credentials and connectivity.

# 5. Configure Python Environment

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install dhanhq pandas numpy python-dotenv
```

# 6. Configure Dhan API Credentials

Create a `.env` file in your project root:

```env
DHAN_CLIENT_ID=your_client_id
DHAN_ACCESS_TOKEN=your_access_token
```

Create `.gitignore`:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

Never upload your API credentials to GitHub or share them in Cursor prompts.

# 7. Simple Practical Example – Fetch Stock Data

Let's build a simple application using Cursor and DhanHQ Agent Skills.

**Objective:** Fetch historical stock market data for RELIANCE and calculate EMA indicators.

## Step 1: Ask Cursor to Generate Code

Open Cursor Agent Chat and enter:

```text
Use the installed DhanHQ Agent Skill.

Create a simple Python application to fetch
historical daily OHLC data for RELIANCE.

Requirements:

1. Use the DhanHQ Python SDK.
2. Resolve the correct security ID.
3. Fetch historical daily candle data.
4. Calculate EMA 9.
5. Calculate EMA 21.
6. Display the latest 10 records.
7. Save the output as CSV.
8. Read credentials from the .env file.
9. Handle API errors.

Create:
- main.py
- requirements.txt

Do not place any live orders.
```

Cursor will analyze the skill documentation and generate the Python implementation.

## Step 2: Review Generated Code

Ask Cursor:

```text
Explain the generated Python code
step by step.

Explain:
1. DhanHQ authentication.
2. Security ID resolution.
3. Historical data API.
4. EMA calculation.
5. CSV export.

Check the code for errors.
Do not execute any trading operation.
```

## Step 3: Run the Application

Execute:

```bash
python main.py
```

If credentials, API access, and instrument parameters are configured correctly, the application should fetch historical data.

Expected output structure:

| Date | Open | High | Low | Close | Volume | EMA 9 | EMA 21 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2026-12-01 | ... | ... | ... | ... | ... | ... | ... |
| 2026-12-02 | ... | ... | ... | ... | ... | ... | ... |
| 2026-12-03 | ... | ... | ... | ... | ... | ... | ... |

The values above are illustrative, not actual market data.

# 8. Build a Simple EMA Crossover Strategy

Now let's extend the application.

Strategy rules:

| Condition | Trading Signal |
|---|---|
| EMA 9 crosses above EMA 21 | BUY |
| EMA 9 crosses below EMA 21 | SELL |

Ask Cursor:

```text
Extend the existing DhanHQ application.

Implement an EMA crossover strategy.

Requirements:

1. Calculate EMA 9.
2. Calculate EMA 21.
3. Generate BUY when EMA 9 crosses above EMA 21.
4. Generate SELL when EMA 9 crosses below EMA 21.
5. Display the latest trading signal.
6. Display the EMA values.
7. Save signals in a CSV file.

Use historical market data.

Do not place live orders.
```

Example output:

```text
Symbol: RELIANCE

EMA 9: 1450.25
EMA 21: 1445.80

Signal: BUY

Strategy: EMA Crossover
Execution: Disabled
```

*Illustrative values only.*

# 9. Explore More DhanHQ Skills

After completing the first example, try these prompts.

### Exercise 1: Option Chain Analyzer

```text
Build a NIFTY option chain analyzer
using DhanHQ Agent Skills.

Display:
- Expiry dates
- Strike prices
- Call OI
- Put OI
- Change in OI
- Implied volatility
- Available Greeks
- Put Call Ratio

Do not execute trades.
```

### Exercise 2: Portfolio Analyzer

```text
Build a Python portfolio analyzer
using DhanHQ Agent Skills.

Fetch:
- Holdings
- Positions
- Available funds
- Profit and loss

Generate a portfolio summary.
Do not modify any positions.
```

### Exercise 3: Backtesting Application

```text
Build an EMA crossover backtesting
application using Python and DhanHQ
historical market data.

Calculate:
- Total trades
- Winning trades
- Losing trades
- Win rate
- Total profit and loss
- Maximum drawdown

Do not place live orders.
```

# 10. Project Structure

After completing the exercises, your project can have this structure:

```text
srp-ai-dhan-algo-trading/
│
├── .agents/
│   └── skills/
│       └── dhanhq/
│           ├── SKILL.md
│           ├── references/
│           ├── scripts/
│           └── examples/
│
├── data/
│
├── strategies/
│   └── ema_crossover.py
│
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

The skill directory may instead be `.cursor/skills/dhanhq/`, depending on the installation method.

# 11. Important Safety Guidelines

- Never expose your Dhan API credentials.
- Never commit `.env` to GitHub.
- Start with historical market data.
- Test strategies using backtesting.
- Validate security IDs, quantities, and order parameters.
- Use a separate risk management layer.
- Require explicit human approval before live orders.
- Review AI-generated code before executing it.

DhanHQ Agent Skills include order confirmation and other safety guardrails, but students must independently validate their applications.

# 12. Official References

- [DhanHQ Agent Skills](https://docs.dhanhq.co/skills)
- [DhanHQ Skills GitHub](https://github.com/dhan-oss/dhanhq-skills)
- [Dhan API Documentation](https://dhanhq.co/docs/v2/)
- [Dhan Python SDK](https://github.com/dhan-oss/DhanHQ-py)
- [Cursor IDE](https://www.cursor.com/)
- [Agent Skills Standard](https://agentskills.io/)

---

## 🎓 SRP AI – Learning Path

```text
Cursor IDE
    ↓
Install DhanHQ Agent Skills
    ↓
Understand Dhan API
    ↓
Fetch Historical Data
    ↓
Calculate Technical Indicators
    ↓
Build Algo Trading Strategies
    ↓
Backtesting
    ↓
AI-Powered Trading Assistant
```

**Happy Learning & Happy Coding!**

**SRP AI – AI-Powered Algorithmic Trading Education**

GitHub: https://github.com/YOUR_USERNAME/srp-ai-dhan-algo-trading

