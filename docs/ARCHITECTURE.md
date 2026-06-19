# PRISM Architecture - Deep Dive

## System Architecture Overview

PRISM implements a sophisticated multi-agent orchestration system using the **Manager/Conductor pattern**. This document provides a detailed technical breakdown of the architecture.

## 1. High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        PRISM System                             │
└─────────────────────────────────────────────────────────────────┘
                              │
                              v
              ┌───────────────────────────────┐
              │  InputRelevanceCritic (Block) │
              │  - Query validation           │
              │  - Harm detection             │
              │  - Scope checking             │
              └───────────────────────────────┘
                              │
                         Valid?
                       /          \
                     Yes           No
                      │             │
                      v             v
          ┌──────────────────┐  REJECT
          │ PrismConductor   │
          │ (Manager Pattern)│
          └──────────────────┘
                      │
          Query Analysis & Routing
                      │
         ┌────────────┼────────────┬─────────────┐
         v            v            v             v
    ┌────────┐ ┌──────────┐ ┌─────────┐  ┌─────────┐
    │Employee│ │Location  │ │Weather  │  │  News   │
    │ Agent  │ │  Agent   │ │ Agent   │  │ Agent   │
    └────────┘ └──────────┘ └─────────┘  └─────────┘
         v            v            v             v
    Execute via Specialist Agent Executors (tools)
         v            v            v             v
    ┌────────────────────────────────────────────┐
    │  Agent Results (with confidence scores)    │
    └────────────────────────────────────────────┘
                      │
                      v
            ┌─────────────────┐
            │SynthesisAgent   │
            │- Combine data   │
            │- Natural lang   │
            │- Calculate conf │
            └─────────────────┘
                      │
                      v
       ┌──────────────────────────────┐
       │ GroundednessCritic           │
       │ Threshold: 0.80 (accept)     │
       │           0.70 (fallback)    │
       └──────────────────────────────┘
                      │
            Confidence >= 0.80?
               /              \
             Yes              No (0.70-0.80)
              │                    │
              v                    v
          RETURN            ┌──────────────────┐
          RESPONSE          │HumanApproval     │
                            │Agent (HTI)       │
                            │- Present query   │
                            │- Request approval│
                            │- Collect feedback│
                            └──────────────────┘
                                   │
                             Approved?
                            /          \
                          Yes           No
                           │             │
                           v             v
                       RETURN         REJECT
                       RESPONSE
```

## 2. Component Architecture

### 2.1 Agents Layer

Each agent inherits from `BaseAgent` and implements the `execute()` method.

#### BaseAgent Class
```python
class BaseAgent:
    - __init__(name, system_prompt)
    - format_response() -> AgentResponse
    - execute() -> AgentResponse  [abstract]
    
class AgentResponse (Pydantic):
    - agent_name: str
    - success: bool
    - data: Any
    - reasoning: Optional[str]
    - confidence: float [0.0-1.0]
```

#### Specialist Agents

**EmployeeAgent**
- Input: Employee name (extracted from query)
- Process: Database lookup via employee_lookup_tool()
- Output: Employee details (name, dept, location, manager, contact)
- Confidence: 0.95 (on success)

**LocationAgent**
- Input: Location name
- Process: Database lookup via location_lookup_tool()
- Output: Coordinates (lat, lon, region)
- Confidence: 0.95 (on success)

**WeatherAgent**
- Input: Location name OR coordinates (lat, lon)
- Process: Weather lookup via weather tools (mock)
- Output: Temperature, condition, humidity, wind speed
- Confidence: 0.90

**NewsAgent**
- Input: Search query or category
- Process: News search via news_search_tool()
- Output: News articles with metadata
- Confidence: 0.85-0.90

**RAGAgent**
- Input: Search query
- Process: Semantic search over documents (mock similarity)
- Output: Relevant documents with relevance scores
- Confidence: 0.80-0.85

### 2.2 Critics Layer

Critics implement quality gates and validation logic.

**InputRelevanceCritic**
```
Purpose: Block irrelevant/harmful queries early
Checks:
  - Query is non-empty
  - Contains relevant keywords
  - No harmful intent keywords
  - Scope is within PRISM capabilities
Returns: success=bool, reason=str
```

**GroundednessCritic**
```
Purpose: Validate output accuracy and confidence
Calculates:
  - confidence_score based on:
    - Number of successful agents (0-1)
    - Agent confidence scores (0-1)
    - Average of both factors
Thresholds:
  - >= 0.80: Accept response
  - 0.70-0.80: Escalate to human
  - < 0.70: Reject response
Returns: confidence, is_grounded, needs_approval
```

**HumanApprovalAgent**
```
Purpose: Human-in-the-loop approval for ambiguous responses
Workflow:
  1. Present original query
  2. Show synthesized response
  3. Display confidence and reason for review
  4. Collect human approval/rejection
  5. Return approval decision and feedback
```

### 2.3 Orchestrator (PrismConductor)

Implements the **Manager/Conductor Pattern**:

```python
class PrismConductor:
    - initialized_agents
    - execute()
      1. Validate input
      2. Analyze query (determine agents needed)
      3. Route to agents
      4. Collect results
      5. Synthesize
      6. Validate output
      7. Escalate if needed
      8. Return response
    - analyze_query(query) -> Dict[agents]
    - execute_agents(analysis) -> Dict[results]
    - orchestrate(query) -> Dict[final_response]
```

**Query Analysis Logic**
```
If query contains:
  - "weather", "temperature", "condition" → activate_weather()
  - "employee", "who", "works" → activate_employee()
  - "location", "where", "city" → activate_location()
  - "news", "article", "cinema" → activate_news()
  - "information", "policy", "benefit" → activate_rag()

Special handling:
  - If weather + employee → auto-add location
  - Parallel vs sequential execution handled
```

### 2.4 Synthesis Layer

**SynthesisAgent**
```
Input: Dict[agent_results]
Process:
  1. Extract data from each agent result
  2. Pattern match query type
  3. Combine results intelligently:
     - Multi-source: "(Name) works in (location). Weather is..."
     - Single source: Format according to query
  4. Generate natural language response
  5. Calculate overall confidence
Output: Formatted response with confidence
```

## 3. Data Flow

### Workflow: "What's the weather where Raghav works?"

```
Step 1: INPUT VALIDATION
  Query: "What's the weather where Raghav works?"
  ↓
  InputRelevanceCritic.execute()
  - Contains "weather" ✓
  - Relevant keywords ✓
  - Non-malicious ✓
  ↓
  Result: valid=True

Step 2: QUERY ANALYSIS
  PrismConductor.analyze_query()
  - Detects: weather ✓, works ✓ (employee)
  - Routing: [employee, location, weather]
  - Agents: 3 needed

Step 3: AGENT EXECUTION (parallel/sequential)
  
  3a. EmployeeAgent.execute("Raghav")
      - Call: employee_lookup_tool("Raghav")
      - DB Query: SELECT * FROM employees WHERE name LIKE '%Raghav%'
      - Result: {name: "Raghav Kumar", location: "Bangalore", ...}
      - Confidence: 0.95
      - Success: True
  
  3b. LocationAgent.execute("Bangalore")
      - Call: location_lookup_tool("Bangalore")
      - DB Query: SELECT * FROM locations WHERE location_name = "Bangalore"
      - Result: {location: "Bangalore", lat: 12.9716, lon: 77.5946, region: "India"}
      - Confidence: 0.95
      - Success: True
  
  3c. WeatherAgent.execute(lat=12.9716, lon=77.5946)
      - Call: weather_lookup_tool(12.9716, 77.5946, "Bangalore")
      - Mock API Response: {temp: 28, condition: "Partly Cloudy", humidity: 65, ...}
      - Confidence: 0.90
      - Success: True

Step 4: SYNTHESIS
  SynthesisAgent.execute(query, {agent_results})
  - Input data:
    - employee_data: {name: "Raghav Kumar", location: "Bangalore", ...}
    - location_data: {lat: 12.9716, lon: 77.5946, ...}
    - weather_data: {temp: 28, condition: "Partly Cloudy", ...}
  - Template match: Multi-source query detected
  - Synthesis:
    "Raghav Kumar works in Bangalore. The current weather there 
     is Partly Cloudy with a temperature of 28°C, humidity at 65%, 
     and wind speed of 12 km/h. Pleasant weather with light winds"
  - Confidence: (0.95 + 0.95 + 0.90) / 3 = 0.933
  - Success: True

Step 5: GROUNDEDNESS CHECK
  GroundednessCritic.execute()
  - All agents successful: 3/3 ✓
  - Agent confidences: [0.95, 0.95, 0.90]
  - Overall confidence: 0.933
  - Threshold (0.80): 0.933 >= 0.80 ✓
  - is_grounded: True
  - needs_approval: False

Step 6: RETURN RESPONSE
  Status: success
  Response: (Synthesized response from Step 4)
  Confidence: 0.933
```

## 4. Data Structures

### AgentResponse Schema
```python
{
  "agent_name": str,
  "success": bool,
  "data": Any,
  "reasoning": str,
  "confidence": float,
  "raw_response": Optional[str]
}
```

### ExecutionLog Entry
```python
(agent_name: str, result: AgentResponse)
```

### Orchestration Result
```python
{
  "status": "success" | "rejected" | "synthesis_failed" | "rejected_by_human",
  "query": str,
  "response": str,
  "confidence": float,
  "execution_log": List[Tuple],
  "reason": Optional[str]  # for non-success statuses
}
```

## 5. Error Handling

### Agent Level
```
try:
  result = agent.execute()
except Exception:
  return AgentResponse(success=False, reasoning=error_msg)
```

### Orchestrator Level
```
1. Query validation fails → Immediate rejection
2. Agent execution fails → Recorded, continue with other agents
3. No successful agents → Synthesis failure
4. Low confidence → Escalate to human
5. Human rejects → Final rejection
```

## 6. Configuration Parameters

```python
# Thresholds
GROUNDEDNESS_THRESHOLD = 0.80        # Accept response
CONFIDENCE_FALLBACK_THRESHOLD = 0.70  # Escalate to human

# Model
MODEL_ID = "claude-3-5-sonnet-20241022"
TEMPERATURE = 0.7
MAX_TOKENS = 2048

# Paths
DB_PATH = "data/employees.db"
CHROMA_DB_PATH = "data/chroma"
```

## 7. Execution Complexity Analysis

### Time Complexity
- Single agent query: O(n) where n = data size
- Multi-agent (parallel): O(max(n₁, n₂, ..., nₖ))
- Multi-agent (sequential): O(n₁ + n₂ + ... + nₖ)

### Space Complexity
- Agent execution: O(result_size)
- Orchestrator memory: O(num_agents + num_results)
- Synthesis: O(combined_result_size)

### Scalability
- **Horizontal**: Add more specialized agents
- **Vertical**: Increase agent sophistication (real APIs, ML models)
- **Distributed**: LangGraph integration for remote execution

## 8. Security Architecture

### Input Validation Layer
```
InputRelevanceCritic checks:
  - Query length (prevent DoS)
  - Character encoding (prevent injection)
  - Keyword filtering (block malicious intent)
```

### Output Validation Layer
```
GroundednessCritic checks:
  - Response grounded in source data
  - No hallucinations
  - Confidence thresholds met
```

### Human Approval Fallback
```
HumanApprovalAgent:
  - Manual review for ambiguous responses
  - Human judgment as final authority
  - Feedback loop for model improvement
```

## 9. Extensibility

### Adding New Agents

1. Inherit from `BaseAgent`
2. Implement `execute()` method
3. Return `AgentResponse` with confidence score
4. Register in `PrismConductor.analyze_query()`
5. Add routing logic

Example:
```python
class EmailAgent(BaseAgent):
    def __init__(self):
        super().__init__("EmailAgent", "Send emails...")
    
    def execute(self, query: str, recipient: str) -> AgentResponse:
        # Implementation
        return self.format_response(True, data={...})
```

### Adding New Critics

1. Inherit from `BaseAgent`
2. Implement validation logic
3. Return success/failure with reasoning
4. Integrate in orchestrator flow

### Adding New Tool Integrations

1. Create new `tools/my_tool.py`
2. Implement tool functions
3. Define JSON schemas
4. Reference in agent execute()

## 10. Performance Optimization

### Current Bottlenecks
1. Sequential agent execution
2. No caching layer
3. No connection pooling to DB
4. Mock APIs vs real APIs

### Optimization Strategies
1. **Parallel Execution**: Use asyncio/ThreadPool
2. **Caching**: Redis layer for frequent queries
3. **Connection Pooling**: SQLAlchemy with connection pool
4. **Real APIs**: Replace mocks with actual service calls
5. **Load Balancing**: Distribute agents across servers
6. **Monitoring**: Trace execution time per agent

## 11. Testing Strategy

### Unit Tests
- Test each agent independently
- Mock tool responses
- Verify output schemas

### Integration Tests
- Test critic validation
- Test synthesis logic
- Test error handling

### E2E Tests
- Full query execution
- Multiple scenarios
- Error scenarios

### Performance Tests
- Query latency
- Concurrency limits
- Memory usage

## 12. Deployment Architecture

### Local CLI (Current)
```
User → main.py → PrismConductor → Agents → Response
```

### REST API (Future)
```
HTTP Client → FastAPI → PrismConductor → Agents → JSON Response
```

### Distributed (LangGraph)
```
Client → API → LangGraph Server → Agent Cluster → Result
```

### Serverless (AWS Lambda)
```
API Gateway → Lambda → PrismConductor → RDS/S3 → Response
```

## 13. Monitoring & Observability

Key metrics to track:
- Query latency per agent
- Agent success rate
- Confidence distribution
- Human approval rate
- System uptime
- Error rate by type

---

**Version**: 1.0.0  
**Last Updated**: 2026-06-19
