# Tavily Setup Instructions

Quick step-by-step guide to enable real-time search in PRISM.

---

## Step 1: Get Tavily API Key

1. Visit https://tavily.com
2. Click "Sign Up" or "Get Started"
3. Create a free account (email verification required)
4. Go to Dashboard → API Keys
5. Copy your API key

---

## Step 2: Install Tavily Python Client

```bash
cd prism-capstone
pip install tavily-python
```

---

## Step 3: Set Environment Variable

### Option A: Linux/Mac (Terminal)

```bash
export TAVILY_API_KEY="your_api_key_here"
```

Then verify:
```bash
echo $TAVILY_API_KEY
```

### Option B: Windows (PowerShell)

```powershell
$env:TAVILY_API_KEY="your_api_key_here"
```

Then verify:
```powershell
$env:TAVILY_API_KEY
```

### Option C: Windows (Command Prompt)

```cmd
set TAVILY_API_KEY=your_api_key_here
```

### Option D: Create .env File

Create `.env` in the project root:

```
TAVILY_API_KEY=your_api_key_here
```

Then load it (in Python):
```python
from dotenv import load_dotenv
load_dotenv()
```

---

## Step 4: Verify Installation

```bash
cd src
python -c "from agents.tavily_agent import TavilyAgent; print('Tavily agent imported successfully')"
```

Should output:
```
Tavily agent imported successfully
```

---

## Step 5: Test with PRISM

### Test 1: Interactive Mode

```bash
cd src
python main.py --interactive
```

Then try these queries:
```
Search for latest artificial intelligence news
What's trending in technology?
Find real-time cryptocurrency information
```

### Test 2: Single Query

```bash
cd src
python main.py --query "Search for Python 3.13 features"
```

### Test 3: Python Script

Create `test_tavily.py`:

```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from orchestrator.orchestrator import PrismConductor

conductor = PrismConductor()

response = conductor.orchestrate(
    "Search for latest AI breakthroughs"
)

print("\n" + "="*80)
print("TAVILY SEARCH RESULTS")
print("="*80)

if 'tavily' in response:
    tavily_result = response['tavily']
    if tavily_result.get('success'):
        print(f"\nResults for: {tavily_result['data']['query']}")
        print(f"Found: {tavily_result['data']['total_results']} results\n")
        
        for i, result in enumerate(tavily_result['data']['results'][:3], 1):
            print(f"{i}. {result['title']}")
            print(f"   Source: {result['source']}")
            print(f"   URL: {result['url']}\n")
    else:
        print("Search failed:", tavily_result.get('reasoning'))
```

Run it:
```bash
python test_tavily.py
```

---

## Step 6: (Optional) Update requirements.txt

Add to `requirements.txt`:

```
tavily-python>=0.1.0
python-dotenv>=1.0.0
```

Then install:
```bash
pip install -r requirements.txt
```

---

## Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'tavily'"

**Solution**:
```bash
pip install tavily-python
```

### Problem: "TAVILY_API_KEY not set"

**Solution**:
```bash
# Verify the environment variable is set
echo $TAVILY_API_KEY  # Linux/Mac
echo %TAVILY_API_KEY%  # Windows

# If not set, use Step 3 above to set it
```

### Problem: "Authentication failed"

**Solution**:
1. Verify API key is correct (copy from dashboard carefully)
2. Check for extra spaces in API key
3. Create new API key in Tavily dashboard if needed
4. Try setting environment variable manually:
   ```bash
   export TAVILY_API_KEY="your_exact_key_from_dashboard"
   ```

### Problem: "Rate limit exceeded"

**Solution**:
- Tavily free plan has limited requests
- Wait before making new searches
- Consider upgrading plan at https://tavily.com
- Check usage at: https://tavily.com/dashboard

### Problem: "Tavily client not initialized"

**Solution**:
1. Make sure API key is set
2. Check tavily-python is installed
3. Verify network connection
4. Check Tavily API status: https://status.tavily.com

---

## Usage Examples

### Quick Search

```bash
cd src
python -c "
from agents.tavily_agent import search_web
results = search_web('machine learning frameworks')
for r in results.get('results', [])[:3]:
    print(f\"- {r['title']}: {r['url']}\")
"
```

### Search from Python

```python
from agents.tavily_agent import TavilyAgent

agent = TavilyAgent()
response = agent.execute("Python 3.13 release notes")

if response.success:
    print(f"Found {len(response.data['results'])} results")
    for result in response.data['results'][:5]:
        print(f"\n{result['title']}")
        print(f"Author: {result['source']}")
        print(f"URL: {result['url']}")
```

### Track a Topic

```python
from agents.tavily_agent import TavilyAgent

agent = TavilyAgent()
response = agent.track_topic("artificial intelligence")

if response.success:
    print(f"Tracking: {response.data['topic']}")
    print(f"Found: {response.data['total_articles']} articles")
    print(f"Trend: {response.data['trend_status']}")
```

---

## File Locations

- **Agent**: `src/agents/tavily_agent.py`
- **Tools**: `src/tools/tavily_tools.py`
- **Integration**: `src/orchestrator/orchestrator.py`
- **Documentation**: `TAVILY_INTEGRATION.md`

---

## What's Included

✅ Real-time web search  
✅ News search  
✅ Real-time trending  
✅ Topic tracking  
✅ AI-powered answers  
✅ Full orchestrator integration  
✅ Error handling  
✅ Rate limiting support  

---

## Pricing

### Tavily Plans

| Plan | Requests/Month | Price | Use Case |
|------|----------------|-------|----------|
| Free | 10-50 | $0 | Testing/Demo |
| Starter | 1,000 | $100 | Small apps |
| Professional | 10,000 | $400 | Production |
| Enterprise | Unlimited | Custom | Large scale |

*Prices as of 2026-06-19. Check https://tavily.com for current rates.*

---

## Next Steps

After setup:

1. **Test locally**: Run test queries
2. **Integrate into workflows**: Add Tavily queries to your automation
3. **Monitor usage**: Check Tavily dashboard for request counts
4. **Optimize**: Fine-tune queries for better results
5. **Scale**: Upgrade plan as needed

---

## Quick Reference

```bash
# Set API key
export TAVILY_API_KEY="your_key_here"

# Install Tavily
pip install tavily-python

# Test in PRISM
cd src
python main.py --query "Search for latest AI news"

# Check if working
python -c "from agents.tavily_agent import TavilyAgent; print(TavilyAgent())"
```

---

## Support

- **Tavily Docs**: https://docs.tavily.com
- **Status**: https://status.tavily.com
- **Support**: support@tavily.com

---

**Ready to use Tavily with PRISM!** ✅
