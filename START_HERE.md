# 🚀 PRISM UI - START HERE

**Status**: Ready to Launch ✅

---

## Launch the Web UI in 30 Seconds

### **Recommended Method (All Platforms)**

```bash
cd C:\Users\vmuser\Documents\ClaudeTest\prism-capstone

python start_ui.py
```

OR

```bash
streamlit run src/streamlit_app.py
```

### **What Happens**

1. Terminal will show startup messages
2. Browser automatically opens to: **http://localhost:8501**
3. You'll see the PRISM interface with 3 tabs: Query, Database, About

### **If Browser Doesn't Open**

Manually open: **http://localhost:8501**

---

## Try These First

### Query Tab - Submit a Query

Type in the text box:
```
Tell me about Raghav Kumar
```

Click **🔍 Submit Query**

Expected result:
```
Employee information for Raghav Kumar
Confidence: ~85%
Agents used: Employee agent
```

---

### Database Tab - Explore Data

**Employees**: Search for employees
- Type "Kumar" in search box
- Hits appear instantly

**Locations**: View all 12 cities
- See coordinates
- View interactive map

**Statistics**: See charts
- Employees by department
- Gender distribution
- City population

---

### About Tab - Learn the System

- Overview of PRISM
- Architecture diagram
- Features list

---

## Stop the Server

Press **Ctrl+C** in the terminal where Streamlit is running

---

## Troubleshooting

### Streamlit Command Not Found

```bash
pip install streamlit
```

Then try again.

### Port 8501 Already in Use

```bash
streamlit run src/streamlit_app.py --server.port 8502
```

Then open: http://localhost:8502

### Database Issues

```bash
cd src
python seed_data.py
```

This recreates the database with 497 employees.

---

## Complete System Overview

### 3 Ways to Use PRISM

1. **CLI** (Command Line)
   ```bash
   python src/main.py --query "Your question"
   ```

2. **Python API**
   ```python
   from orchestrator import PrismConductor
   conductor = PrismConductor()
   result = conductor.orchestrate("Your question")
   ```

3. **Web UI** (Streamlit) ← **You are here!**
   ```bash
   streamlit run src/streamlit_app.py
   ```

---

## Component Overview

**PRISM System Has:**

- 6 Specialist Agents (Employee, Location, Weather, News, RAG, Tavily)
- 3 Quality Critics (Input validation, Confidence scoring, Human approval)
- SQLite Database (497 employees, 12 cities)
- Multi-source synthesis engine
- Real-time web search (optional Tavily)

---

## Features

### Query Mode
- Ask questions about employees
- Get weather information
- Search news articles
- Track real-time trends
- **Confidence scores** show how accurate the response is
- **Execution trace** shows which agents processed your query

### Database Mode
- Browse 497 employees
- See geographic distribution
- View department statistics
- Interactive map visualization

### About Mode
- System documentation
- Architecture explanation
- Feature overview

---

## Example Queries to Try

```
Employee Queries:
- "Tell me about Priya Sharma"
- "Show all employees in Sales"
- "List people in Bangalore"

Location Queries:
- "What cities are we in?"
- "Show employees in London"
- "Where is the Paris office?"

Weather Queries:
- "What's the weather in Paris?"
- "Weather where Raghav works?"

Advanced (requires Tavily API key):
- "Search for latest Python news"
- "What's trending in AI?"
```

---

## Files & Locations

| What | Where |
|------|-------|
| Main UI | `src/streamlit_app.py` |
| Database | `data/employees.db` |
| Launcher | `start_ui.py` OR `run_streamlit.bat` |
| Guides | `STREAMLIT_*.md` files |
| Docs | `README.md` |

---

## System Requirements

- Python 3.9+
- 500 MB RAM
- Port 8501 available
- Any web browser

---

## Next Steps

1. **Launch Now**
   ```
   python start_ui.py
   ```

2. **Try a Query**
   ```
   "Tell me about employees in Engineering"
   ```

3. **Explore Database**
   ```
   Go to Database tab → Search for employees
   ```

4. **Check Stats**
   ```
   Go to Database → Statistics to see charts
   ```

---

## Performance Tips

- **First Query**: May take 2-3 seconds (system initializing)
- **Subsequent Queries**: 1 second (cached)
- **Database Search**: <100ms (instant)
- **Map Load**: 2-3 seconds first time

---

## Need Help?

Check these files:
- `LAUNCH_STREAMLIT.md` - Detailed launch guide
- `STREAMLIT_SETUP.md` - Complete setup
- `STREAMLIT_QUICKSTART.md` - 5-minute guide
- `README.md` - Full documentation

---

## 🎯 Ready to Launch?

```bash
cd C:\Users\vmuser\Documents\ClaudeTest\prism-capstone
python start_ui.py
```

**Browser opens to**: http://localhost:8501

**Enjoy PRISM!** 🤖

---

*Status: Production Ready*  
*All systems: GO*  
*Ready to launch: YES*
