# PRISM Streamlit - Connection Error Troubleshooting

**Problem**: Cannot connect to http://localhost:8501

---

## Quick Fix (Try These First)

### 1. Make Sure Streamlit is Running

Check if you see this in your terminal:
```
Local URL: http://localhost:8501
```

If NOT, the server isn't running. Follow "Starting Fresh" below.

### 2. Check the Port

Port 8501 might be in use by another application.

**Solution**: Use a different port
```bash
cd src
streamlit run streamlit_app.py --server.port=8502
```

Then open: http://localhost:8502

### 3. Clear Browser Cache

- Press **Ctrl+Shift+Delete** or **Cmd+Shift+Delete**
- Clear "All time" or "Last 24 hours"
- Close and reopen browser

### 4. Try a Different Browser

- Chrome → Firefox
- Firefox → Edge
- Safari → Chrome

---

## Recommended Launch Methods

### Windows - Method 1 (Double-click)
```
Double-click: RUN_UI.bat
```

Opens command window and starts Streamlit automatically.

### Windows - Method 2 (PowerShell)
```powershell
.\RUN_UI.ps1
```

Or right-click → "Run with PowerShell"

### Windows - Method 3 (Command Prompt)
```cmd
cd C:\Users\vmuser\Documents\ClaudeTest\prism-capstone\src
streamlit run streamlit_app.py
```

### Linux/Mac
```bash
cd ~/prism-capstone/src
streamlit run streamlit_app.py
```

Or use shell script:
```bash
./RUN_UI.sh
```

---

## Starting Fresh

### Step 1: Verify Everything is Installed
```bash
pip install streamlit pandas folium streamlit-folium
```

### Step 2: Check Database
```bash
# From prism-capstone directory
cd src
python -c "
import database
employees = database.list_all_employees()
print(f'Database has {len(employees)} employees')
"
```

Should output: `Database has 497 employees`

### Step 3: Test Imports
```bash
# From prism-capstone/src directory
python -c "
from orchestrator.orchestrator import PrismConductor
from database import list_all_employees
print('All imports OK!')
"
```

Should output: `All imports OK!`

### Step 4: Launch
```bash
streamlit run streamlit_app.py
```

Look for output like:
```
Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501

You can now view your Streamlit app in your browser.
```

### Step 5: Open in Browser
Click the URL or manually open: **http://localhost:8501**

---

## Common Issues & Solutions

### Issue: "StreamLit command not found"

**Solution**:
```bash
pip install streamlit
```

### Issue: "ModuleNotFoundError: No module named 'streamlit'"

**Solution**:
```bash
pip install streamlit pandas folium streamlit-folium
```

### Issue: "ModuleNotFoundError: No module named 'orchestrator'"

**Solution**: Make sure you run from the `src` directory
```bash
cd src
streamlit run streamlit_app.py
```

### Issue: "Port 8501 is already in use"

**Solution 1**: Stop other processes using port 8501
```bash
# Windows
netstat -ano | findstr 8501

# Linux/Mac
lsof -i :8501
```

**Solution 2**: Use a different port
```bash
streamlit run streamlit_app.py --server.port=8502
```

### Issue: Browser shows "ERR_CONNECTION_REFUSED"

**Solution 1**: Wait 5 seconds for Streamlit to start

**Solution 2**: Make sure terminal shows server is running
```
Local URL: http://localhost:8501
```

**Solution 3**: Try with explicit IP
```
http://127.0.0.1:8501
```

### Issue: Connection timeout

**Solution 1**: Check if Python process is running
```bash
# Windows
tasklist | find "python"

# Linux/Mac
ps aux | grep python
```

**Solution 2**: Restart Streamlit
- Press Ctrl+C in terminal
- Wait 2 seconds
- Run `streamlit run streamlit_app.py` again

### Issue: "ERROR: The working directory of the Streamlit server"

**Solution**: Run from correct directory
```bash
cd C:\Users\vmuser\Documents\ClaudeTest\prism-capstone\src
streamlit run streamlit_app.py
```

---

## Advanced Troubleshooting

### Check All Dependencies
```bash
python -c "
import sys
print('Python:', sys.version)
try:
    import streamlit
    print('Streamlit:', streamlit.__version__)
except: print('Streamlit: NOT INSTALLED')
try:
    import pandas
    print('Pandas: OK')
except: print('Pandas: NOT INSTALLED')
try:
    import folium
    print('Folium: OK')
except: print('Folium: NOT INSTALLED')
"
```

### Test UI Script
```bash
cd src
python -c "
import sys
sys.path.insert(0, '.')
from orchestrator.orchestrator import PrismConductor
from database import list_all_employees
print('[OK] PrismConductor imported')
print('[OK] Database imported')
print('[OK] Ready to launch!')
"
```

### Run with Debug Output
```bash
streamlit run streamlit_app.py --logger.level=debug
```

### Check Firewall
Windows Defender Firewall might block Streamlit:
1. Open Windows Defender Firewall
2. Click "Allow an app through firewall"
3. Find Python
4. Check both "Private" and "Public"
5. Click OK

---

## Network Access

### From Same Computer
```
http://localhost:8501
```

### From Another Computer on Same Network
Terminal shows:
```
Network URL: http://192.168.x.x:8501
```

Use that address from another computer.

### From Internet (not recommended - security risk)
Would require port forwarding and HTTPS setup. Not recommended for local testing.

---

## Reset Everything

If nothing works, do a complete reset:

```bash
# 1. Stop Streamlit (Ctrl+C in terminal)

# 2. Reinstall dependencies
pip uninstall -y streamlit pandas folium streamlit-folium
pip install streamlit pandas folium streamlit-folium

# 3. Recreate database
cd src
python seed_data.py

# 4. Verify imports
python -c "
from orchestrator.orchestrator import PrismConductor
from database import list_all_employees
print('All OK!')
"

# 5. Launch
streamlit run streamlit_app.py
```

---

## Getting Help

If still stuck, tell me:

1. What command did you run?
   ```bash
   # Copy the exact command
   ```

2. What's the error message?
   ```
   # Copy all terminal output
   ```

3. What OS are you on?
   - Windows 10/11/Server
   - macOS
   - Linux (Ubuntu/CentOS/other)

---

## Working Setup Checklist

- [ ] Python 3.9+ installed
- [ ] Streamlit installed (`pip list | grep streamlit`)
- [ ] All dependencies installed (`pip list | grep -E 'pandas|folium'`)
- [ ] Database exists (`data/employees.db`)
- [ ] Database has data (497 employees)
- [ ] Can import within src dir (`python -c "from orchestrator...`)
- [ ] Streamlit starts without errors
- [ ] Terminal shows "Local URL: http://localhost:8501"
- [ ] Browser can access the URL
- [ ] UI loads with 3 tabs (Query, Database, About)

---

## Quick Reference

| Task | Command |
|------|---------|
| Start (Windows batch) | `RUN_UI.bat` |
| Start (PowerShell) | `.\RUN_UI.ps1` |
| Start (Direct) | `cd src && streamlit run streamlit_app.py` |
| Stop | Press `Ctrl+C` in terminal |
| Different port | `streamlit run streamlit_app.py --server.port=8502` |
| Test imports | `cd src && python -c "from orchestrator import...` |
| Reinstall deps | `pip install -r requirements.txt` |
| Reset everything | Remove `venv/` folder, run `pip install...` |

---

**Still having issues?** Run `RUN_UI.bat` and share the full terminal output.
