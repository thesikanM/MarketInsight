# MarketInsight - Setup & Run Instructions

## 🚀 Quick Start (Recommended)

### Option 1: Automatic Setup (Easiest)

Simply double-click one of these files in your project directory:

**For Windows Command Prompt:**
```
QUICK_START.bat
```

**For PowerShell:**
```
START_APP.ps1
```

These scripts will:
1. ✓ Check system requirements
2. ✓ Install Python dependencies
3. ✓ Install Frontend dependencies
4. ✓ Start the backend server
5. ✓ Start the frontend server
6. ✓ Open the app in your browser

---

## 📋 Manual Setup (If Automatic Fails)

### Prerequisites
- Python 3.13+
- Node.js v22+
- npm 10+

### Step 1: Install Python Dependencies

Open Command Prompt or PowerShell in the project directory:

```bash
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies

```bash
cd frontend
npm install
cd ..
```

### Step 3: Start Backend Server

Open a new terminal window and run:

```bash
python main.py
```

Expected output:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 4: Start Frontend Server

Open another terminal window and run:

```bash
cd frontend
npm run dev
```

Expected output:
```
VITE v7.2.4  ready in XXX ms
➜  Local:   http://localhost:5173/
```

### Step 5: Access the Application

Open your browser and go to:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **Health Check**: http://localhost:8000/health

---

## 🔧 Troubleshooting

### Issue: "Python not found"
**Solution:** Install Python from https://www.python.org/downloads/

### Issue: "Node.js not found"
**Solution:** Install Node.js from https://nodejs.org/

### Issue: Port 8000 already in use
**Solution:** 
```bash
# Kill the process using port 8000
netstat -ano | findstr :8000
taskkill /pid <PID> /f
```

### Issue: Port 5173 already in use
**Solution:**
```bash
# Kill the process using port 5173
netstat -ano | findstr :5173
taskkill /pid <PID> /f
```

### Issue: "npm ERR! code ERESOLVE"
**Solution:**
```bash
cd frontend
npm install --legacy-peer-deps
cd ..
```

### Issue: "vite not found"
**Solution:**
```bash
cd frontend
npm install
cd ..
```

### Issue: Backend won't start
**Solution:** Make sure your `.env` file has a valid OpenAI API key:
```env
OPENAI_API_KEY=sk-your-actual-key-here
```

---

## 📝 Environment Variables

Create or update `.env` file in the project root:

```env
# Required: OpenAI API Key
OPENAI_API_KEY=sk-your-openai-api-key

# Optional: Langfuse Configuration
LANGFUSE_PUBLIC_KEY=your_public_key
LANGFUSE_SECRET_KEY=your_secret_key
LANGFUSE_HOST=https://cloud.langfuse.com
```

Get your OpenAI API key from: https://platform.openai.com/api-keys

---

## 🌐 Application URLs

Once running, access the application at:

| Service | URL |
|---------|-----|
| Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |
| Health Check | http://localhost:8000/health |

---

## 💡 Usage Examples

### Ask about stock prices:
```
"What is the current price of Apple stock?"
"Show me Tesla's stock price"
```

### Get financial data:
```
"Show me Microsoft's balance sheet"
"What are the latest earnings for Google?"
```

### Get news and analysis:
```
"What's the latest news for Amazon?"
"Show me analyst recommendations for Netflix"
```

---

## 🛑 Stopping the Application

1. Close the Backend window (or press Ctrl+C)
2. Close the Frontend window (or press Ctrl+C)

---

## 📞 Support

If you encounter issues:

1. Check that both Python and Node.js are installed
2. Verify your OpenAI API key is valid
3. Make sure ports 8000 and 5173 are available
4. Try running the automatic setup script again
5. Check the terminal output for error messages

---

## ✅ Verification Checklist

- [ ] Python 3.13+ installed
- [ ] Node.js v22+ installed
- [ ] `.env` file has valid OpenAI API key
- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:5173
- [ ] Browser can access http://localhost:5173
- [ ] Can send messages to the AI agent

---

**Happy analyzing! 📈**
