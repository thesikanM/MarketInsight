# MarketInsight

> AI-Powered Stock Market Analysis Platform

An intelligent conversational platform that provides real-time stock market analysis, financial data, and investment insights powered by advanced AI agents.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Documentation](#api-documentation)
- [Available Tools](#available-tools)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

MarketInsight is an AI-powered platform that combines advanced language models with financial data APIs to deliver intelligent stock market analysis. Users can ask natural language questions about stocks, and the AI agent responds with comprehensive financial insights, real-time data, and actionable analysis.

The platform leverages:
- **LangChain & LangGraph** for intelligent agent orchestration
- **OpenAI GPT models** for natural language understanding and generation
- **Yahoo Finance API** for real-time and historical financial data
- **FastAPI** for high-performance backend services

---

## ✨ Features

### Core Capabilities
- 🤖 **Conversational AI Interface** - Ask questions in natural language
- 📊 **Real-Time Stock Data** - Current prices, historical trends, and market analysis
- 💼 **Financial Statements** - Balance sheets, income statements, and cash flow analysis
- 📈 **Technical Analysis** - Historical data and trend analysis
- 👥 **Ownership Data** - Institutional holders, major shareholders, and insider transactions
- ⭐ **Analyst Insights** - Recommendations and analyst ratings
- 🔍 **Company Research** - Comprehensive company information and financial ratios
- 💰 **Dividend & Splits** - Historical dividend payments and stock split information

### Technical Features
- Real-time streaming responses
- Session-based conversation management
- Comprehensive error handling
- Observability and tracing with Langfuse
- CORS-enabled API for cross-origin requests
- RESTful API design

---

## 🛠 Technology Stack

### Backend
| Component | Technology | Purpose |
|-----------|-----------|---------|
| Framework | FastAPI | High-performance async API |
| AI/ML | LangChain, LangGraph | Agent orchestration |
| LLM | OpenAI GPT-4o-mini | Language understanding |
| Data | YFinance | Financial data retrieval |
| Observability | Langfuse | Tracing and monitoring |
| Server | Uvicorn | ASGI server |

### Frontend
| Component | Technology | Purpose |
|-----------|-----------|---------|
| Framework | React | UI framework |
| Build Tool | Vite | Fast build tool |
| Language | TypeScript | Type-safe development |
| Styling | CSS3 | Modern styling |

### Development
- Python 3.10+
- Node.js 16+
- pip (Python package manager)
- npm (Node package manager)

---

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.10 or higher** - [Download](https://www.python.org/downloads/)
- **Node.js 16 or higher** - [Download](https://nodejs.org/)
- **Git** - [Download](https://git-scm.com/)
- **OpenAI API Key** - [Get one](https://platform.openai.com/api-keys)

### System Requirements
- RAM: 4GB minimum (8GB recommended)
- Disk Space: 2GB for dependencies
- Internet Connection: Required for API calls

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/thesikanM/MarketInsight.git
cd MarketInsight
```

### 2. Set Up Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-api-key-here
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_HOST=https://cloud.langfuse.com
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Frontend Dependencies

```bash
cd frontend
npm install
cd ..
```

---

## ⚡ Quick Start

### Option 1: Automated Setup (Windows)

Run the quick start script:

```bash
./QUICK_START.bat
```

Or with PowerShell:

```powershell
./START_APP.ps1
```

### Option 2: Manual Setup

**Terminal 1 - Start Backend:**

```bash
python main.py
```

The backend will start on `http://localhost:8000`

**Terminal 2 - Start Frontend:**

```bash
cd frontend
npm run dev
```

The frontend will start on `http://localhost:5173`

### Option 3: Using HTML Interface

Simply open `index.html` in your browser to use the standalone chat interface.

---

## 📁 Project Structure

```
MarketInsight/
├── MarketInsight/
│   ├── components/
│   │   ├── agent.py              # AI agent configuration
│   │   └── __init__.py
│   ├── utils/
│   │   ├── tools.py              # Financial analysis tools
│   │   ├── logger.py             # Logging configuration
│   │   └── __init__.py
│   └── __init__.py
├── config/
│   ├── config.py                 # Application configuration
│   └── __init__.py
├── frontend/                     # React application
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
├── main.py                       # FastAPI server entry point
├── requirements.txt              # Python dependencies
├── index.html                    # Standalone chat interface
├── README.md                     # This file
└── .env                          # Environment variables
```

---

## 📡 API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "ok",
  "message": "Service is running"
}
```

#### Chat API
```http
POST /api/chat
Content-Type: application/json
```

**Request Body:**
```json
{
  "prompt": {
    "content": "What is the current price of Apple?",
    "id": "msg_1",
    "role": "user"
  },
  "threadId": "thread_123",
  "responseId": "resp_1"
}
```

**Response:**
```
Streaming text response with financial analysis
```

---

## 🔧 Available Tools

The AI agent has access to 16 specialized financial analysis tools:

| Tool | Description |
|------|-------------|
| `get_stock_price` | Current stock price for a given ticker |
| `get_historical_data` | Historical price data within date range |
| `get_stock_news` | Latest news and updates for a stock |
| `get_balance_sheet` | Company balance sheet data |
| `get_income_statement` | Company income statement |
| `get_cash_flow` | Company cash flow statement |
| `get_company_info` | Company profile and key metrics |
| `get_dividends` | Dividend payment history |
| `get_splits` | Stock split history |
| `get_institutional_holders` | Institutional ownership data |
| `get_major_shareholders` | Major shareholder information |
| `get_mutual_fund_holders` | Mutual fund ownership data |
| `get_insider_transactions` | Insider buy/sell transactions |
| `get_analyst_recommendations` | Analyst ratings and recommendations |
| `get_analyst_recommendations_summary` | Summary of analyst recommendations |
| `get_ticker` | Company ticker lookup by name |

---

## ⚙️ Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for GPT models | Yes |
| `LANGFUSE_PUBLIC_KEY` | Langfuse public key for tracing | No |
| `LANGFUSE_SECRET_KEY` | Langfuse secret key for tracing | No |
| `LANGFUSE_HOST` | Langfuse host URL | No |

### Application Settings

Edit `config/config.py` to customize:
- Model parameters
- API timeouts
- Logging levels
- Cache settings

---

## 🐛 Troubleshooting

### Backend Won't Start

**Error:** `Port 8000 already in use`

**Solution:**
```bash
# Find process using port 8000
netstat -ano | findstr :8000

# Kill the process (Windows)
taskkill /PID <PID> /F
```

### OpenAI API Connection Error

**Error:** `APIConnectionError: Connection error`

**Solution:**
- Verify your OpenAI API key is valid
- Check internet connection
- Ensure firewall allows outbound HTTPS connections
- The app will fall back to demo mode if API is unavailable

### Frontend Not Loading

**Error:** `Cannot GET /`

**Solution:**
- Ensure backend is running on port 8000
- Check CORS settings in `main.py`
- Clear browser cache and reload

### Dependencies Installation Failed

**Solution:**
```bash
# Clear pip cache
pip cache purge

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use TypeScript for frontend code
- Add tests for new features
- Update documentation as needed

---

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on [GitHub](https://github.com/thesikanM/MarketInsight/issues)
- Contact: [Your Contact Information]

---

## 🙏 Acknowledgments

- [OpenAI](https://openai.com/) for GPT models
- [LangChain](https://langchain.com/) for agent framework
- [Yahoo Finance](https://finance.yahoo.com/) for financial data
- [FastAPI](https://fastapi.tiangolo.com/) for web framework

---

**Last Updated:** May 2026  
**Version:** 1.0.0