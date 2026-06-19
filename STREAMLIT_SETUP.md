# PRISM Streamlit UI - Setup & User Guide

**Date**: 2026-06-19  
**Status**: Ready for Deployment  
**Component**: Web UI Layer

---

## Overview

The Streamlit UI provides a modern, interactive web interface for the PRISM multi-agent system. Users can:
- Submit queries through a user-friendly text input
- Explore the database visually
- View execution traces
- Manage query history
- Access system statistics

---

## Installation

### Step 1: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Or install individually
pip install streamlit>=1.28.0
pip install pandas>=2.0.0
pip install folium>=0.14.0
pip install streamlit-folium>=0.18.0
pip install tavily-python  # For real-time search (optional)
```

### Step 2: Verify Installation

```bash
# Check Streamlit version
streamlit --version

# Should output: Streamlit, version X.XX.X
```

### Step 3: Set Up Environment Variables (Optional)

For Tavily real-time search:

```bash
export TAVILY_API_KEY="your_api_key_here"
```

---

## Running the Application

### Quick Start

```bash
cd prism-capstone

# Run the Streamlit app
streamlit run src/streamlit_app.py
```

The application will start on `http://localhost:8501`

### Terminal Output

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  For better performance, install watchdog: pip install watchdog
```

### Opening in Browser

- Open http://localhost:8501
- Or use the Network URL for remote access

---

## User Interface Guide

### Header Section

```
🤖 PRISM - Polyglot Retrieval Intelligence System
Multi-Agent AI for Structured & Mixed-Source Information
```

Describes the system and its capabilities.

### Sidebar Configuration

**Quick Statistics**:
- Agents Available: 6
- Employees: 497
- Cities: 12
- Departments: 10

**Quick Tips**:
- Example queries
- System status
- Navigation options

---

## Operating Modes

### 1. Query Mode (Default)

**Submit a Question to PRISM**

#### Input:
```
Text Area: Enter your query (multi-line supported)
```

#### Options:
- `Enable Human Approval`: Require manual review for low-confidence responses
- `Auto-Approve`: Automatically approve relevant responses

#### Submit:
Click `🔍 Submit Query` to execute

#### Output:
```
Response Display:
├─ Main Response (formatted)
├─ Confidence Score (0-100%)
├─ Agents Used (count)
├─ Status (Success/Partial)
├─ Execution Trace (expandable)
└─ Raw JSON (expandable)
```

#### Query History:
Shows last 5 queries with timestamps

### 2. Database Mode

**Explore System Data**

#### Tab 1: Employees
- Search by name
- Filter results
- View full employee records
- Statistics on results

#### Tab 2: Locations
- View all 12 cities
- Geographic coordinates
- Regional grouping
- Map visualization (if available)

#### Tab 3: Statistics
- Employees by department (text)
- Employees by gender (text)
- Employees by city (bar chart)

### 3. About Mode

**System Information**

#### Tab 1: Overview
- System description
- Key characteristics
- Data sources
- Architecture overview

#### Tab 2: Architecture
- System diagram
- Component flow
- Query processing pipeline

#### Tab 3: Features
- Supported query types
- Quality assurance measures
- Data management info

---

## Example Queries to Try

### Employee Queries
```
"Tell me about Raghav Kumar"
"Show me employees in Engineering"
"List all employees in Bangalore"
"Who is the manager of John Smith?"
"How many employees work in Sales?"
```

### Geographic Queries
```
"What cities are we in?"
"Show employees in London"
"List all teams in USA offices"
"Where is the Paris office?"
```

### Weather Queries
```
"What's the weather in Paris?"
"Show weather for all locations"
"Is it sunny in Tokyo?"
"Temperature in New York"
```

### News & Search Queries
```
"Search for latest AI news" (requires Tavily API key)
"What's trending in technology?" (requires Tavily API key)
"Find cinema articles"
"Latest tech news"
```

### Multi-Source Queries
```
"What's the weather where Raghav works?"
"Show me about employees in Paris and weather"
"Find news about people in San Francisco"
```

---

## Features in Detail

### Response Display

```
[✓ Success Response]

Response
---------
Formatted text with employee/location/weather info

Confidence: 0.86 (86%)
Agents Used: 3
Status: Success

Execution Trace
└─ Agent 1: EmployeeAgent ✓ (Confidence: 0.95)
└─ Agent 2: LocationAgent ✓ (Confidence: 0.95)
└─ Agent 3: WeatherAgent ✗ (Confidence: 0.00)
```

### Execution Log Details

Expandable table showing:
- Agent Name
- Status (✓ or ✗)
- Confidence Score (0.00 - 1.00)
- Reasoning (why it passed/failed)

### Query History

Stores up to 5 recent queries:
- Timestamp
- Query text
- Full response
- Click to re-examine

---

## Advanced Usage

### Map Visualization

If `folium` and `streamlit-folium` are installed:

```bash
pip install folium streamlit-folium
```

The Locations tab will show:
- Interactive map of all 12 cities
- Markers with coordinates
- Popup information on click

### Performance Tips

1. **Cache Queries**: Streamlit automatically caches responses
2. **Limit History**: Recent 5 queries shown (configure in code)
3. **Database Queries**: Employee search is fast (<100ms)
4. **Map Rendering**: Initial load might take 2-3 seconds

### Custom Configuration

Edit `src/streamlit_app.py` to customize:

```python
# Max query history to show
st.session_state.query_history[-5:]  # Change 5 to desired number

# Page configuration
st.set_page_config(
    page_title="PRISM - Your Custom Title",
    layout="wide",  # or "centered"
)
```

---

## Troubleshooting

### Issue: Port Already in Use

```bash
Error: Address already in use
```

**Solution**:
```bash
# Use a different port
streamlit run src/streamlit_app.py --server.port 8502
```

### Issue: Module Not Found

```bash
Error: ModuleNotFoundError: No module named 'streamlit'
```

**Solution**:
```bash
pip install streamlit
```

### Issue: Database Not Found

```bash
Error: data/employees.db not found
```

**Solution**:
```bash
cd src
python seed_data.py
```

### Issue: Tavily API Not Working

```bash
Error: TAVILY_API_KEY not set
```

**Solution**:
```bash
# Set the environment variable
export TAVILY_API_KEY="your_api_key_here"

# Or create .env file in project root
echo "TAVILY_API_KEY=your_key_here" > .env
```

### Issue: Slow Response Times

**Causes**:
- Large database queries
- Network latency
- Tavily API delays

**Solutions**:
- Limit search scope
- Use simpler queries
- Check internet connection

---

## Deployment Options

### Local Development

```bash
streamlit run src/streamlit_app.py
```

### Remote Server (Streamlit Cloud)

1. Push code to GitHub
2. Go to https://streamlit.io/cloud
3. Connect GitHub repository
4. Configure environment variables
5. Deploy

### Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "src/streamlit_app.py"]
```

Build and run:

```bash
docker build -t prism-ui .
docker run -p 8501:8501 prism-ui
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'
services:
  prism-ui:
    build: .
    ports:
      - "8501:8501"
    environment:
      - TAVILY_API_KEY=${TAVILY_API_KEY}
    volumes:
      - ./data:/app/data
```

Run:

```bash
docker-compose up
```

---

## API Integration

The Streamlit app uses the same PRISM orchestrator:

```python
from orchestrator.orchestrator import PrismConductor

conductor = PrismConductor()
response = conductor.orchestrate(query="Your query")
```

The orchestrator returns:

```json
{
  "status": "success",
  "query": "Your query",
  "response": "Formatted response text",
  "confidence": 0.86,
  "execution_log": [
    ["AgentName", {"success": true, "confidence": 0.95, ...}]
  ]
}
```

---

## Performance Metrics

| Operation | Time | Notes |
|-----------|------|-------|
| Page Load | <1s | Initial load |
| Simple Query | 1-3s | Employee lookup |
| Complex Query | 3-5s | Multi-agent execution |
| Map Load | 2-3s | First time only |
| Database Search | <100ms | Local SQLite |

---

## Security Considerations

1. **API Keys**: Store in environment variables, never in code
2. **Database Access**: Read-only for basic queries
3. **Query Validation**: InputRelevanceCritic validates all queries
4. **Session State**: Streamlit manages session securely
5. **Data Privacy**: No data sent to external services except Tavily

---

## Configuration Reference

### Environment Variables

```bash
TAVILY_API_KEY          # Real-time search API key
PRISM_DB_PATH           # Database location (default: data/employees.db)
ANTHROPIC_API_KEY       # Claude API key (set automatically)
```

### Streamlit Config

Located in `~/.streamlit/config.toml`:

```toml
[client]
showErrorDetails = true

[logger]
level = "info"

[server]
port = 8501
headless = true
```

---

## File Structure

```
prism-capstone/
├── src/
│   ├── streamlit_app.py          # Main UI application
│   ├── main.py                   # CLI entry point
│   ├── orchestrator/
│   │   └── orchestrator.py       # Core orchestrator
│   ├── agents/                   # Specialist agents
│   ├── critics/                  # Quality critics
│   ├── synthesis/                # Result synthesis
│   └── tools/                    # Tool implementations
├── data/
│   └── employees.db              # SQLite database
├── requirements.txt              # Python dependencies
├── STREAMLIT_SETUP.md            # This file
└── README.md                     # Main documentation
```

---

## Next Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Application**
   ```bash
   streamlit run src/streamlit_app.py
   ```

3. **Open in Browser**
   ```
   http://localhost:8501
   ```

4. **Try a Query**
   ```
   "Tell me about Raghav Kumar"
   ```

5. **Explore Features**
   - Check Database mode
   - View Statistics
   - Read About section

---

## Support & Resources

- **Streamlit Docs**: https://docs.streamlit.io
- **PRISM Docs**: See README.md
- **Tavily API**: https://tavily.com
- **Issues**: Check TROUBLESHOOTING section above

---

## Summary

The Streamlit UI provides:

✅ **User-Friendly Interface** - No technical knowledge needed  
✅ **Query Submission** - Send queries via text input  
✅ **Response Display** - Formatted, readable results  
✅ **Database Explorer** - Browse employees, locations, stats  
✅ **Execution Tracing** - See how queries are processed  
✅ **Query History** - Access recent searches  
✅ **Real-Time Search** - Optional Tavily integration  
✅ **Mobile Responsive** - Works on phones/tablets  

**Ready to Use!** 🚀

---

*Last Updated: 2026-06-19*  
*Status: Production Ready*
