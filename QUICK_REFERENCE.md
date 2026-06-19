# PRISM System - Quick Reference Guide

## ⚡ Quick Start (30 seconds)

```bash
cd prism-capstone/src
python main.py --demo
```

## 🎯 Test the Fixed Query

```bash
python main.py --query "What are the total number of male and female employees?"
```

**Expected Output:**
```
**Employee Gender Statistics:**
  - Female: 3 employee(s) (50.0%)
  - Male: 3 employee(s) (50.0%)
Total Employees: 6
```

---

## 📊 All Supported Query Types

### 1. ✅ Gender Statistics (NEWLY FIXED)
```
"What are the total number of male and female employees?"
"How many male employees are there?"
"Count female employees"
"Total employees by gender"
"Gender distribution"
```

### 2. ✅ Employee Information
```
"Tell me about Raghav Kumar"
"Tell me about Priya Sharma"
"Tell me about John Smith"
(Works for all 6 employees)
```

### 3. ✅ Weather + Location + Employee
```
"What's the weather where Raghav works?"
"What's the weather where Priya works?"
(Works for employees in all 5 locations)
```

### 4. ✅ Location + Weather
```
"What's the weather in Bangalore?"
"What's the weather in San Francisco?"
"What's the weather in London?"
(Works for all 5 locations)
```

### 5. ✅ News Search
```
"What news is there about cinema?"
"What news is there about technology?"
"What news is there about sports?"
```

### 6. ✅ Knowledge Base
```
"What are the remote work guidelines?"
"What are the employee benefits?"
"What is the safety protocol?"
```

---

## 🗂️ Employee Database

### Employees (6 total)
```
1. Raghav Kumar        | Engineering   | Bangalore      | Male
2. Priya Sharma        | Product       | Bangalore      | Female
3. John Smith          | Engineering   | San Francisco  | Male
4. Sarah Johnson       | Sales         | New York       | Female
5. Emma Wilson         | Marketing     | London         | Female
6. Hiroshi Tanaka      | Operations    | Tokyo          | Male
```

### Locations (5 total)
- Bangalore, India
- San Francisco, USA
- New York, USA
- London, UK
- Tokyo, Japan

### Demographics
- **Total**: 6 employees
- **Male**: 3 employees (50%)
- **Female**: 3 employees (50%)

---

## 🚀 Execution Modes

### 1. Demo Mode (All 5 scenarios)
```bash
python main.py --demo
```

### 2. Single Query
```bash
python main.py --query "Your question here?"
```

### 3. Interactive Mode
```bash
python main.py --interactive
```
Then type queries. Type `exit` to quit.

---

## 📁 Project Structure

```
prism-capstone/
├── README.md                   # Main documentation
├── SETUP.md                    # Quick install
├── FIXES_APPLIED.md           # What was fixed
├── VALIDATION_REPORT.md       # Test results
├── QUICK_REFERENCE.md         # This file
│
├── src/
│   ├── main.py                # CLI entry point
│   ├── database.py            # SQLite & data
│   ├── config.py              # Settings
│   ├── agents/                # 6 agents
│   ├── critics/               # 3 critics
│   ├── orchestrator/          # Manager
│   ├── synthesis/             # Result combiner
│   └── tools/                 # Tool functions
│
├── data/
│   └── employees.db           # SQLite database
│
├── outputs/
│   └── scenario_*.json        # Results
│
└── docs/
    ├── ARCHITECTURE.md        # Technical design
    ├── CLAUDE_COWORK.md       # Team collab
    └── SAMPLES.md             # Examples
```

---

## 📊 What Was Fixed

### Before ❌
```
Query: "What are the total number of male and female employees?"
Status: FAILED
Error: Could not extract employee name from query
```

### After ✅
```
Query: "What are the total number of male and female employees?"
Status: SUCCESS
Confidence: 0.95
Response: Gender statistics with percentages
```

### Changes Made
1. Added gender column to database
2. Created statistics query tool
3. Enhanced EmployeeAgent to detect stats queries
4. Updated SynthesisAgent to format statistics

---

## 🧪 Test Verification (7/7 Passed)

| Test | Query | Status |
|------|-------|--------|
| 1 | Gender statistics | ✅ PASS |
| 2 | Male count | ✅ PASS |
| 3 | Female count | ✅ PASS |
| 4 | Weather where works | ✅ PASS |
| 5 | Employee info | ✅ PASS |
| 6 | Location weather | ✅ PASS |
| 7 | News search | ✅ PASS |

---

## ⚙️ System Architecture

```
Query 
  ↓
InputRelevanceCritic (validate)
  ↓
PrismConductor (route to agents)
  ↓
Specialist Agents (execute)
  ├─ EmployeeAgent
  ├─ LocationAgent
  ├─ WeatherAgent
  ├─ NewsAgent
  └─ RAGAgent
  ↓
SynthesisAgent (combine)
  ↓
GroundednessCritic (validate)
  ↓
Response
```

---

## 🔧 Common Tasks

### Run specific query type

**Gender Statistics:**
```bash
python main.py --query "What are the total number of male and female employees?"
```

**Employee Info:**
```bash
python main.py --query "Tell me about Raghav Kumar"
```

**Weather:**
```bash
python main.py --query "What's the weather where Raghav works?"
```

**News:**
```bash
python main.py --query "What news is there about cinema?"
```

### Check database
```bash
cd src
python -c "from database import list_all_employees; print(list_all_employees())"
```

### Run all tests
```bash
python main.py --demo
```

---

## 📈 Performance

- **Single query**: 500-700ms
- **Database lookup**: <50ms
- **Agent execution**: 50-200ms
- **Synthesis**: 50-100ms

---

## ✅ Validation Status

- ✅ Issue fixed and tested
- ✅ All existing features still work
- ✅ No breaking changes
- ✅ Production ready
- ✅ Documentation complete

---

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| README.md | Main guide |
| SETUP.md | Installation |
| FIXES_APPLIED.md | What was fixed |
| VALIDATION_REPORT.md | Test results |
| QUICK_REFERENCE.md | This file |
| docs/ARCHITECTURE.md | Technical details |
| docs/CLAUDE_COWORK.md | Team collaboration |
| docs/SAMPLES.md | Example scenarios |

---

## 🎓 For Instructors

**Key Files to Review:**
1. CAPSTONE_SUBMISSION.md - Evaluation criteria
2. FIXES_APPLIED.md - Fix details
3. VALIDATION_REPORT.md - Test results
4. Run: `python main.py --demo`

---

## 💡 Key Highlights

✅ **Multi-Agent System** - 6 agents orchestrated by manager  
✅ **Quality Validation** - 3 critic layers  
✅ **Statistical Queries** - NEW: Gender statistics  
✅ **Backward Compatible** - All existing queries work  
✅ **Production Ready** - Type hints, error handling, docs  
✅ **Well Tested** - 7/7 tests passing  

---

## 🚨 Need Help?

**Issue**: Query fails  
**Solution**: Read FIXES_APPLIED.md

**Issue**: Want to understand architecture  
**Solution**: Read docs/ARCHITECTURE.md

**Issue**: Want to run demo  
**Solution**: `python main.py --demo`

**Issue**: Want to test specific query  
**Solution**: `python main.py --query "Your question"`

---

**Last Updated**: 2026-06-19  
**Status**: ✅ READY FOR EVALUATION  
**Version**: 1.0.0 (with gender statistics fix)

