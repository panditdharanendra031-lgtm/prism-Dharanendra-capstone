# PRISM Streamlit UI - Quick Start Guide

Get the web UI running in 5 minutes.

---

## Installation (2 minutes)

### Step 1: Install Streamlit

```bash
pip install streamlit>=1.28.0 pandas folium streamlit-folium
```

### Step 2: Install All Dependencies

```bash
cd prism-capstone
pip install -r requirements.txt
```

---

## Running the App (1 minute)

### Start the Streamlit Server

```bash
cd prism-capstone
streamlit run src/streamlit_app.py
```

### Open in Browser

The app will automatically open at:
```
http://localhost:8501
```

Or manually visit it in your browser.

---

## First Query (2 minutes)

### Try This Query

1. Go to **Query** tab (default)
2. Paste this in the text area:
```
Tell me about Raghav Kumar
```
3. Click **🔍 Submit Query**

### Expected Output

```
Response:
Employee Information:
  - Name: Raghav Kumar (or similar)
  - Department: Engineering/HR/etc
  - Location: Bangalore
  - Email: raghav@company.com

Confidence: 0.86 (86%)
Agents Used: 1-3
Status: Success
```

---

## Explore Features

### Database Tab

**Employees**: Search for employees by name
- Type in search box
- View matching records
- See all details

**Locations**: See all 12 cities
- View coordinates
- Map view (if available)
- Regional grouping

**Statistics**: System overview
- Employees by department (chart)
- Employees by gender
- Employees by city

### About Tab

- System overview
- Architecture diagram
- Supported features

---

## Example Queries

### Employee Queries
```
"Tell me about Priya Sharma"
"Show all employees in Bangalore"
"List people in Sales department"
"How many employees are there?"
```

### Location Queries
```
"What cities are we in?"
"Show employees in London"
"Where is the Paris office?"
```

### Weather Queries
```
"What's the weather in Paris?"
"Show temperature in Tokyo"
"Weather where John works?"
```

### Advanced (Requires Tavily API Key)
```
"Search for latest AI news"
"What's trending in Python?"
"Find real-time tech updates"
```

---

## Setting Up Tavily (Optional - 3 minutes)

To enable real-time search:

### Step 1: Get API Key

- Visit https://tavily.com
- Sign up (free)
- Copy your API key

### Step 2: Set Environment Variable

**Linux/Mac**:
```bash
export TAVILY_API_KEY="your_api_key_here"
```

**Windows (PowerShell)**:
```powershell
$env:TAVILY_API_KEY="your_api_key_here"
```

**Windows (Command Prompt)**:
```cmd
set TAVILY_API_KEY=your_api_key_here
```

### Step 3: Restart Streamlit

```bash
streamlit run src/streamlit_app.py
```

### Step 4: Try a Search Query

```
"Search for latest machine learning news"
"What's trending in AI?"
```

---

## Troubleshooting

### App Won't Start

**Error**: "No module named streamlit"

**Fix**:
```bash
pip install streamlit
```

### Port Already in Use

**Error**: "Address already in use"

**Fix**:
```bash
streamlit run src/streamlit_app.py --server.port 8502
```

### Database Not Found

**Error**: "employees.db not found"

**Fix**:
```bash
cd src
python seed_data.py
```

### Tavily Not Working

**Error**: "TAVILY_API_KEY not set"

**Fix**:
```bash
export TAVILY_API_KEY="your_key_here"
```

---

## UI Overview

```
┌─────────────────────────────────────────┐
│  Sidebar                    Main Content │
├─────────────────────────────────────────┤
│                                         │
│  [Query/DB/About] ← Tabs               │
│                                         │
│  System Status:   ┌──────────────────┐ │
│  - 6 Agents      │  Query Input     │ │
│  - 497 Emp       │  (text area)     │ │
│  - 12 Cities     │                  │ │
│  - 10 Depts      │ Submit Query     │ │
│                  └──────────────────┘ │
│  Quick Tips:    ┌──────────────────┐ │
│  Examples...    │  Response        │ │
│                 │  Display         │ │
│                 │  (formatted)     │ │
│                 └──────────────────┘ │
│                                         │
└─────────────────────────────────────────┘
```

---

## Common Tasks

### Search for an Employee

1. Go to **Database** → **Employees**
2. Type name in search box
3. View results
4. Click to expand full details

### View All Cities

1. Go to **Database** → **Locations**
2. See list of 12 cities
3. View coordinates
4. See map (if available)

### Track Query History

1. After submitting a query
2. Scroll down to "Query History"
3. Click on previous queries to view again
4. Latest 5 queries shown

### Export Results

1. Look for "View raw JSON response"
2. Click to expand
3. Copy JSON data
4. Save to file

---

## Tips & Tricks

### Faster Queries
- Use specific keywords
- Keep queries short
- Try employee names exactly

### Better Results
- Use full names when searching
- Specify city for location queries
- Include context for complex queries

### Debugging
- Check "Execution Trace" for what agents ran
- View confidence score
- See raw JSON for debugging

---

## File Locations

| File | Purpose |
|------|---------|
| `src/streamlit_app.py` | Main UI code |
| `data/employees.db` | Database |
| `requirements.txt` | Dependencies |
| `STREAMLIT_SETUP.md` | Full setup guide |

---

## Key Features

✅ **Easy Query Input** - Just type your question  
✅ **Instant Responses** - Multi-agent processing  
✅ **Database Explore** - Browse employees & data  
✅ **Statistics** - Charts and graphs  
✅ **History** - Track recent searches  
✅ **Debug Info** - See how query was processed  
✅ **Mobile Friendly** - Works on any device  
✅ **Real-Time Search** - Optional Tavily integration  

---

## Next Steps

1. ✅ Run: `streamlit run src/streamlit_app.py`
2. ✅ Try: Submit a query
3. ✅ Explore: Database tab
4. ✅ Configure: Tavily API (optional)
5. ✅ Share: URL with team members

---

## Support

**Issue?** Check the full guide:
- `STREAMLIT_SETUP.md` - Detailed setup
- `README.md` - Full documentation
- `ARCHITECTURE_VERIFICATION.md` - System architecture

---

**You're ready!** 🚀

Run this command and start querying:

```bash
streamlit run src/streamlit_app.py
```
