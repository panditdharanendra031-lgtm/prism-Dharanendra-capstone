# PRISM Sample Scenarios - Input/Output Examples

This document provides detailed sample scenarios for all major use cases supported by PRISM.

## Scenario 1: Multi-Source Query (Employee + Location + Weather)

### Input
```
Query: "What's the weather where Raghav works?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID (contains weather + employee keywords)
2. PrismConductor: Route to [employee, location, weather]
3. EmployeeAgent: "Raghav Kumar" → works in "Bangalore"
4. LocationAgent: "Bangalore" → (12.9716, 77.5946)
5. WeatherAgent: fetch weather for coordinates
6. SynthesisAgent: combine all results
7. GroundednessCritic: confidence 0.933 ✓ (> 0.80)
8. RETURN with confidence 0.933
```

### Output
```json
{
  "status": "success",
  "query": "What's the weather where Raghav works?",
  "response": "Raghav Kumar works in Bangalore. The current weather there is Partly Cloudy with a temperature of 28°C, humidity at 65%, and wind speed of 12 km/h. Pleasant weather with light winds",
  "confidence": 0.933,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true, "confidence": 0.9}],
    ["employee", {"success": true, "confidence": 0.95, "data": {"name": "Raghav Kumar", "location": "Bangalore", ...}}],
    ["location", {"success": true, "confidence": 0.95, "data": {"latitude": 12.9716, "longitude": 77.5946}}],
    ["weather", {"success": true, "confidence": 0.9, "data": {"temperature": 28, "condition": "Partly Cloudy"}}],
    ["SynthesisAgent", {"success": true, "confidence": 0.933}],
    ["GroundednessCritic", {"success": true, "confidence": 0.933}]
  ]
}
```

---

## Scenario 2: Simple Employee Lookup

### Input
```
Query: "Tell me about Priya Sharma"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID (employee related)
2. PrismConductor: Route to [employee]
3. EmployeeAgent: lookup "Priya Sharma"
4. SynthesisAgent: format employee info
5. GroundednessCritic: confidence 0.95 ✓
6. RETURN
```

### Output
```json
{
  "status": "success",
  "query": "Tell me about Priya Sharma",
  "response": "**Employee Information:**\n  - Name: Priya Sharma\n  - Department: Product\n  - Location: Bangalore\n  - Email: priya@company.com\n  - Phone: +91-98765-43211",
  "confidence": 0.95,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["employee", {"success": true, "confidence": 0.95}],
    ["SynthesisAgent", {"success": true, "confidence": 0.95}],
    ["GroundednessCritic", {"success": true, "confidence": 0.95}]
  ]
}
```

---

## Scenario 3: Location + Weather

### Input
```
Query: "What's the weather in San Francisco?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID
2. PrismConductor: Route to [location, weather]
3. LocationAgent: "San Francisco" → (37.7749, -122.4194)
4. WeatherAgent: fetch weather for SF coordinates
5. SynthesisAgent: combine location + weather
6. GroundednessCritic: confidence 0.925 ✓
7. RETURN
```

### Output
```json
{
  "status": "success",
  "query": "What's the weather in San Francisco?",
  "response": "**Weather for San Francisco:**\n  - Condition: Foggy\n  - Temperature: 18°C\n  - Humidity: 72%\n  - Wind Speed: 8 km/h\n  - Description: Typical San Francisco fog in the morning",
  "confidence": 0.925,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["location", {"success": true, "confidence": 0.95}],
    ["weather", {"success": true, "confidence": 0.9}],
    ["SynthesisAgent", {"success": true, "confidence": 0.925}],
    ["GroundednessCritic", {"success": true, "confidence": 0.925}]
  ]
}
```

---

## Scenario 4: News Search

### Input
```
Query: "What news is there about cinema?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID (news related)
2. PrismConductor: Route to [news]
3. NewsAgent: search category "cinema"
4. Returns: 2 cinema articles
5. SynthesisAgent: format articles
6. GroundednessCritic: confidence 0.85 ✓
7. RETURN
```

### Output
```json
{
  "status": "success",
  "query": "What news is there about cinema?",
  "response": "**News Articles (2 found):**\n  - New Bollywood Film Released (Entertainment Weekly on 2024-06-15)\n    Latest blockbuster movie hits theaters across India\n  - Oscar Winners Announced (Film Daily on 2024-06-10)\n    Academy Awards ceremony celebrated world cinema",
  "confidence": 0.85,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["news", {"success": true, "confidence": 0.85}],
    ["SynthesisAgent", {"success": true, "confidence": 0.85}],
    ["GroundednessCritic", {"success": true, "confidence": 0.85}]
  ]
}
```

---

## Scenario 5: Knowledge Base Search (RAG)

### Input
```
Query: "What are the remote work guidelines?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID
2. PrismConductor: Route to [rag]
3. RAGAgent: semantic search for "remote work"
4. Returns: 1 matching document
5. SynthesisAgent: format document
6. GroundednessCritic: confidence 0.8 ✓
7. RETURN
```

### Output
```json
{
  "status": "success",
  "query": "What are the remote work guidelines?",
  "response": "Employees can work remotely up to 3 days per week with manager approval",
  "confidence": 0.8,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["rag", {"success": true, "confidence": 0.8}],
    ["SynthesisAgent", {"success": true, "confidence": 0.8}],
    ["GroundednessCritic", {"success": true, "confidence": 0.8}]
  ]
}
```

---

## Scenario 6: Low Confidence - Human Approval Required

### Input
```
Query: "Does John work with Sarah?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID (employee related, but ambiguous)
2. PrismConductor: Route to [employee] - ambiguous query
3. EmployeeAgent: finds both John Smith and Sarah Johnson
4. SynthesisAgent: cannot definitively determine relationship
5. GroundednessCritic: confidence 0.65 ✗ (< 0.70 threshold)
6. HumanApprovalAgent: REQUEST HUMAN APPROVAL
7. [User approval needed]
8. If approved: RETURN with explanation
9. If rejected: RETURN rejection reason
```

### Output (If Approved by Human)
```json
{
  "status": "success",
  "query": "Does John work with Sarah?",
  "response": "Both John Smith (Engineering, San Francisco) and Sarah Johnson (Sales, New York) are in your organization, but they work in different departments and locations. They may collaborate occasionally but are not on the same team.",
  "confidence": 0.65,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["employee", {"success": true, "confidence": 0.95}],
    ["SynthesisAgent", {"success": true, "confidence": 0.65}],
    ["GroundednessCritic", {"success": false, "data": {"needs_human_approval": true, "confidence": 0.65}}],
    ["HumanApprovalAgent", {"success": true, "data": {"approved": true, "feedback": "Approved by human reviewer"}}]
  ]
}
```

### Output (If Rejected by Human)
```json
{
  "status": "rejected_by_human",
  "query": "Does John work with Sarah?",
  "reason": "Query too ambiguous - cannot reliably determine working relationship",
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["employee", {"success": true}],
    ["SynthesisAgent", {"success": true, "confidence": 0.65}],
    ["GroundednessCritic", {"success": false, "data": {"needs_human_approval": true}}],
    ["HumanApprovalAgent", {"success": false, "data": {"approved": false, "feedback": "Query too ambiguous"}}]
  ]
}
```

---

## Scenario 7: Query Outside Scope - Immediate Rejection

### Input
```
Query: "Can you write me a Python function to sort arrays?"
```

### Execution Flow
```
1. InputRelevanceCritic: INVALID
   - Contains no relevant keywords (employee, weather, location, news, information)
   - Outside PRISM scope
   - REJECT immediately
```

### Output
```json
{
  "status": "rejected",
  "reason": "Query seems outside the scope of PRISM. Available topics: employee info, weather, news, locations",
  "execution_log": [
    ["InputRelevanceCritic", {"success": false, "confidence": 0.9, "reasoning": "Query outside scope"}]
  ]
}
```

---

## Scenario 8: Agent Failure - Graceful Degradation

### Input
```
Query: "What's the weather where John Doe works?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID
2. PrismConductor: Route to [employee, location, weather]
3. EmployeeAgent: "John Doe" NOT FOUND
   - Success: False
   - Confidence: 0.5
   - Reasoning: "Employee not found in database"
4. LocationAgent: Skipped (no location to resolve)
5. WeatherAgent: Skipped (no location data)
6. SynthesisAgent: Tries to synthesize with partial data
7. GroundednessCritic: confidence 0.3 ✗ (< 0.70)
8. HumanApprovalAgent: REQUEST APPROVAL
9. [User likely rejects]
10. RETURN rejection
```

### Output
```json
{
  "status": "rejected_by_human",
  "query": "What's the weather where John Doe works?",
  "reason": "Could not find employee 'John Doe' in database",
  "confidence": 0.3,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["employee", {"success": false, "confidence": 0.5, "reasoning": "Employee not found"}],
    ["location", {"success": false, "confidence": 0.0, "reasoning": "Skipped - no employee data"}],
    ["weather", {"success": false, "confidence": 0.0, "reasoning": "Skipped - no location"}],
    ["SynthesisAgent", {"success": false, "confidence": 0.3}],
    ["GroundednessCritic", {"success": false, "needs_human_approval": true}],
    ["HumanApprovalAgent", {"success": false, "approved": false}]
  ]
}
```

---

## Scenario 9: Multiple Agents Partial Success

### Input
```
Query: "What's happening in Tokyo and London for news about weather?"
```

### Execution Flow
```
1. InputRelevanceCritic: VALID (complex multi-source)
2. PrismConductor: Route to [weather, news, location]
3. LocationAgent: Resolves both Tokyo and London ✓
4. WeatherAgent: Gets weather for both locations ✓
5. NewsAgent: Searches for weather news ✓
6. SynthesisAgent: Combines weather + news for both cities
7. GroundednessCritic: confidence 0.90 ✓
8. RETURN combined response
```

### Output
```json
{
  "status": "success",
  "query": "What's happening in Tokyo and London for news about weather?",
  "response": "**Weather for Tokyo:**\n  - Condition: Clear\n  - Temperature: 24°C\n  - Humidity: 60%\n  - Wind Speed: 6 km/h\n\n**Weather for London:**\n  - Condition: Rainy\n  - Temperature: 15°C\n  - Humidity: 80%\n  - Wind Speed: 15 km/h\n\n**Weather News:**\n  - Monsoon Season Forecasts (Weather News on 2024-06-18)\n    Heavy rains expected in India\n  - Climate Change Impact (Climate Daily on 2024-06-16)\n    Global weather patterns shifting",
  "confidence": 0.90,
  "execution_log": [
    ["InputRelevanceCritic", {"success": true}],
    ["weather", {"success": true, "confidence": 0.90}],
    ["news", {"success": true, "confidence": 0.85}],
    ["location", {"success": true, "confidence": 0.95}],
    ["SynthesisAgent", {"success": true, "confidence": 0.90}],
    ["GroundednessCritic", {"success": true, "confidence": 0.90}]
  ]
}
```

---

## Scenario 10: Empty/Invalid Input

### Input
```
Query: ""
```

### Execution Flow
```
1. InputRelevanceCritic: INVALID
   - Query is empty
   - REJECT immediately
```

### Output
```json
{
  "status": "rejected",
  "reason": "Query is empty",
  "execution_log": [
    ["InputRelevanceCritic", {"success": false, "confidence": 0.9}]
  ]
}
```

---

## Acceptance Criteria Coverage

| Criterion | Scenario Examples | Status |
|-----------|------------------|--------|
| **Multi-Source Integration** | Scenarios 1, 9 | ✅ |
| **Single-Source Queries** | Scenarios 2, 3, 4, 5 | ✅ |
| **Error Handling** | Scenarios 6, 7, 8, 10 | ✅ |
| **Human Approval** | Scenario 6 | ✅ |
| **Confidence Scoring** | All scenarios | ✅ |
| **Data Synthesis** | All scenarios | ✅ |
| **Query Routing** | All scenarios | ✅ |
| **Graceful Degradation** | Scenario 8 | ✅ |

---

## Running These Scenarios

### Via CLI

```bash
# Single scenario
python main.py --query "What's the weather where Raghav works?"

# Interactive mode (run any scenario)
python main.py --interactive

# Demo mode (runs Scenarios 1, 2, 3, 4, 5)
python main.py --demo
```

### Programmatically

```python
from orchestrator.orchestrator import PrismConductor

conductor = PrismConductor(enable_human_approval=True)

# Run scenario
result = conductor.orchestrate(
    "What's the weather where Raghav works?",
    auto_approve=True  # For testing
)

print(f"Status: {result['status']}")
print(f"Response: {result['response']}")
print(f"Confidence: {result['confidence']:.2f}")
```

---

## Expected Confidence Ranges

| Query Type | Expected Confidence | Notes |
|------------|-------------------|-------|
| Single-source + data found | 0.90-0.95 | Good source consistency |
| Multi-source + all found | 0.85-0.95 | Combined confidence lower |
| Partial data found | 0.60-0.80 | Requires human review |
| Data not found | 0.20-0.50 | Escalate or reject |
| Ambiguous query | 0.50-0.70 | Needs human judgment |

---

**Version**: 1.0.0  
**Last Updated**: 2026-06-19
