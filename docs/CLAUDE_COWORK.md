# Claude Cowork Integration Guide

## Overview

PRISM is designed to leverage **Claude Cowork** for multi-person collaborative development. This guide explains how to use Cowork for simultaneous development of different system components.

## Team Structure

PRISM is optimized for a 5-person team working in parallel:

| Role | Responsibility | Claude Session | Focus |
|------|----------------|----------------|-------|
| **Infrastructure Engineer** | Database, orchestrator, configuration | Session 1 | Backend setup |
| **Agent Developer** | Specialist agents, tools | Session 2 | Agent development |
| **Critic Developer** | Safety & quality critics | Session 3 | Validation logic |
| **Integration Engineer** | Synthesis, output formatting | Session 4 | Data integration |
| **QA / Testing** | Scenarios, validation, docs | Session 5 | Quality assurance |

## Collaboration Points

### 1. Shared State Management

All agents write to `/src` and communicate via:
- **AgentResponse** schema (defined in `base_agent.py`)
- **PrismConductor** orchestrator state
- **Execution logs** for debugging

```python
# Example shared schema all agents must implement
from base_agent import AgentResponse

response = AgentResponse(
    agent_name="MyAgent",
    success=True,
    data={...},
    confidence=0.95
)
```

### 2. Agent Development Workflow

**Agent Developer (Session 2)** implements agents:

```python
# src/agents/my_agent.py

class MyAgent(BaseAgent):
    def __init__(self):
        super().__init__("MyAgent", "system prompt")
    
    def execute(self, query: str, **kwargs) -> AgentResponse:
        # Implementation
        return self.format_response(
            success=True,
            data=result_data,
            confidence=0.95
        )
```

**Infrastructure Engineer (Session 1)** registers agent:

```python
# src/orchestrator/orchestrator.py

def execute_agents(self, analysis):
    for agent_name in analysis["agents_to_activate"]:
        if agent_name == "my_agent":
            result = self.my_agent.execute(query)
            results["my_agent"] = result
```

### 3. Tool Development Workflow

**Agent Developer** creates tool implementation:
```python
# src/tools/my_tool.py

def my_tool(param1: str, param2: str) -> dict:
    # Implementation
    return {"status": "success", "data": {...}}

MY_TOOL_SCHEMA = {
    "name": "my_tool",
    "description": "Tool description",
    "input_schema": {...}
}
```

**Infrastructure Engineer** integrates into configuration:
```python
# .claude/settings.json
{
  "tools": [
    {
      "name": "my_tool",
      "description": "...",
      "schema": {...}
    }
  ]
}
```

### 4. Critic Development Workflow

**Critic Developer (Session 3)** implements validation:

```python
# src/critics/my_critic.py

class MyCritic(BaseAgent):
    def evaluate(self, data):
        # Validation logic
        return success, score, reason
    
    def execute(self, **kwargs) -> AgentResponse:
        is_valid, score, reason = self.evaluate(...)
        return self.format_response(True, data={...})
```

**Integration Engineer (Session 4)** integrates into pipeline:

```python
# src/orchestrator/orchestrator.py

critic_result = self.my_critic.execute(...)
if not critic_result.success:
    return {"status": "validation_failed"}
```

### 5. Synthesis Integration

**Integration Engineer** combines all agent results:

```python
# src/synthesis/synthesis_agent.py

def synthesize_response(self, query, agent_results):
    # Combine data from all agents
    # Generate natural language response
    # Calculate confidence
    return synthesis_result
```

### 6. Testing & Validation

**QA / Testing** validates complete workflows:

```python
# tests/test_prism.py

def test_scenario_weather_where_works():
    conductor = PrismConductor()
    result = conductor.orchestrate(
        "What's the weather where Raghav works?"
    )
    
    assert result["status"] == "success"
    assert result["confidence"] > 0.80
    assert "Raghav" in result["response"]
    assert "weather" in result["response"]
```

## Cowork Synchronization Points

### Daily Sync Points

```
09:00 - Morning Standup
├─ Infrastructure Engineer: Database schema, orchestrator progress
├─ Agent Developer: New agents, tool implementations
├─ Critic Developer: Validation logic, thresholds
├─ Integration Engineer: Synthesis status, output formats
└─ QA: Test results, issue reports

12:00 - Mid-day Check-in
├─ Share execution logs from testing
├─ Discuss blockers
└─ Realign priorities

17:00 - End-of-day Sync
├─ Commit changes to shared repo
├─ Update documentation
└─ Plan for next day
```

### Integration Workflow

```
1. Infrastructure (Session 1)
   - Sets up database schema
   - Creates base orchestrator
   - Pushes to main branch

2. Agent Developer (Session 2) & Critic Developer (Session 3)
   - Implement components in parallel
   - Push to feature branches
   - PR reviews from Infrastructure

3. Integration Engineer (Session 4)
   - Merges approved PRs
   - Tests combinations
   - Updates synthesis layer

4. QA (Session 5)
   - Runs full test suite
   - Documents scenarios
   - Reports issues

5. All Team
   - Review results
   - Iterate on failures
   - Prepare for next sprint
```

## Communication Patterns

### GitHub Issues for Coordination

Infrastructure Engineer creates issues:
```markdown
## Agent Development
- [ ] EmployeeAgent implementation
  - Assigned to: Agent Developer
  - Blocked by: Database schema
  - Due: Sprint 2

## Tool Development
- [ ] Weather API integration
  - Assigned to: Agent Developer
  - Reviews needed from: Integration Engineer
  - Due: Sprint 2
```

### Shared Documentation

Each session contributes to docs:

```
Infrastructure Engineer:
  - Database schema in ARCHITECTURE.md
  - Config parameters in CLAUDE.md
  
Agent Developer:
  - Agent specifications in ARCHITECTURE.md
  - Tool documentation in tools/README.md
  
Critic Developer:
  - Validation logic in ARCHITECTURE.md
  - Thresholds in config.py
  
Integration Engineer:
  - Synthesis algorithm in ARCHITECTURE.md
  - Data flow examples in docs/
  
QA:
  - Test scenarios in tests/
  - Sample inputs/outputs in docs/SAMPLES.md
```

## Parallel Development Example

### Day 1 Morning

Infrastructure Engineer (Session 1):
```bash
# Sets up structure
src/
├── __init__.py
├── database.py (Employee, Location tables)
├── config.py (thresholds, paths)
└── orchestrator/
    └── orchestrator.py (base PrismConductor)
```

While simultaneously:

Agent Developer (Session 2):
```bash
# Prepares agent interfaces
src/agents/
├── base_agent.py (review & understand)
├── employee_agent.py (in progress)
├── location_agent.py (in progress)
└── weather_agent.py (in progress)
```

Critic Developer (Session 3):
```bash
# Implements validators
src/critics/
├── input_relevance_critic.py (in progress)
├── groundedness_critic.py (in progress)
└── human_approval_agent.py (in progress)
```

### Day 1 Afternoon

Infrastructure Engineer:
- Pushes database & orchestrator base to main

Agent Developer:
- Implements agents using pushed orchestrator
- Creates PRs for each agent

Critic Developer:
- Implements critics using pushed orchestrator
- Creates PRs for each critic

Integration Engineer (Session 4):
- Reviews PRs from Agent & Critic developers
- Merges approved code

QA (Session 5):
- Runs tests on merged code
- Identifies integration issues

### Day 2 Morning

All team members sync:
- Review integration test results
- Resolve any conflicts
- Plan next components

Integration Engineer:
- Implements synthesis layer
- Integrates all components

QA:
- Tests end-to-end workflows
- Documents scenarios

## Code Review Process

### PR Template

```markdown
# Agent/Critic Implementation: [Name]

## Description
What does this component do?

## Implementation Details
- Uses: [specific base classes, patterns]
- Follows: [AgentResponse schema, error handling]
- Confidence: [how is confidence calculated?]

## Testing
- Unit tests: [test cases]
- Integration ready: [how it integrates]

## Team Ownership
- Primary: [Session/Developer]
- Review needed from: [Infrastructure/Integration]
```

### Review Checklist

Infrastructure Engineer reviews:
- [ ] Follows AgentResponse schema
- [ ] Uses correct base classes
- [ ] Database queries proper (if applicable)
- [ ] Configuration references correct

Integration Engineer reviews:
- [ ] Output format compatible with synthesis
- [ ] Confidence score within range [0.0, 1.0]
- [ ] Error handling complete
- [ ] Logging appropriate

QA reviews:
- [ ] Tested with sample inputs
- [ ] Edge cases handled
- [ ] Documentation complete

## Shared Utilities

Create shared modules for common functionality:

```python
# src/utils/validators.py
def validate_confidence(score: float) -> bool:
    return 0.0 <= score <= 1.0

def validate_agent_response(response: AgentResponse) -> bool:
    # Validation logic all agents must pass

# src/utils/formatters.py
def format_response_for_synthesis(response: dict) -> dict:
    # Standard formatting for synthesis layer

# src/utils/metrics.py
class PerformanceTracker:
    def log_agent_execution(self, agent_name, duration, success)
    def get_stats() -> dict
```

## Conflict Resolution

### Common Conflicts

**Scenario**: Two agents try to resolve same dependency

**Resolution**:
1. Infrastructure Engineer schedules sync
2. Decide: serial execution vs parallel with merge
3. Update orchestrator logic
4. Both agents implement agreed approach
5. QA validates

**Scenario**: Different competence thresholds

**Resolution**:
1. Critic Developer & Integration Engineer discuss
2. Reference config.py thresholds
3. Discuss pros/cons of each approach
4. Make decision, document rationale
5. QA tests with both thresholds

## Documentation Synchronization

All sessions update shared docs:

```
## .claude/CLAUDE.md
- Agent specifications (updated by Agent Developer)
- Critic specifications (updated by Critic Developer)
- Config parameters (updated by Infrastructure Engineer)

## docs/ARCHITECTURE.md
- Data flows (updated by Integration Engineer)
- Component interactions (updated by all)
- Error scenarios (updated by QA)

## docs/SAMPLES.md
- Example scenarios (written by QA)
- Expected outputs (written by QA & Integration)

## README.md
- Run instructions (updated by Infrastructure)
- Sample queries (updated by QA)
- Status (updated by QA)
```

## Tools & Integration

### Git Workflow

```bash
# Each session works on feature branch
git checkout -b feature/my-component

# Push regularly
git push origin feature/my-component

# Create PR for team review
gh pr create --base main --title "Feature: My Component"

# Infrastructure Engineer merges to main
git merge feature/my-component
```

### Testing Automation

```bash
# Pre-commit hooks for all sessions
# scripts/pre-commit.sh

pytest tests/ --cov=src
black src/
flake8 src/
mypy src/
```

### Shared Logging

```python
# All sessions log to same logfile
import logging

logging.basicConfig(
    filename='logs/prism.log',
    level=logging.INFO,
    format='[%(asctime)s] [%(name)s] %(message)s'
)

# Infrastructure logs orchestrator
# Agents log execution
# Critics log validation
# Integration logs synthesis
```

## Success Metrics

Team achieves goals when:

✅ All agents implemented and passing tests
✅ Critics validating output correctly
✅ Synthesis producing coherent responses
✅ End-to-end scenarios working
✅ Documentation complete and accurate
✅ Code review quality high
✅ Test coverage > 80%
✅ No merge conflicts in main branch

## Troubleshooting

### Agent not being called

1. Check `analyze_query()` routing logic (Infrastructure)
2. Verify agent is initialized in `__init__` (Infrastructure)
3. Review keyword matching in query analysis (Agent Developer)

### Low confidence scores

1. Review agent confidence calculation (Agent Developer)
2. Check groundedness thresholds (Critic Developer)
3. Validate synthesis weighting (Integration Engineer)

### Integration failures

1. Log execution flow (all sessions interested)
2. Check AgentResponse schema compliance (Infrastructure)
3. Review data type compatibility (Integration Engineer)

### Performance issues

1. Profile agent execution (QA)
2. Identify bottleneck components (relevant developer)
3. Optimize or parallelize (Infrastructure/relevant dev)

---

## Summary

Claude Cowork enables PRISM development via:

1. **Parallel Component Development**: 5 team members working simultaneously
2. **Clear Integration Points**: Well-defined interfaces between components
3. **Shared State Management**: Common schemas and logging
4. **Regular Synchronization**: Daily standups and PR reviews
5. **Comprehensive Documentation**: Shared reference for all team members

**Result**: Professional multi-agent AI system built collaboratively using Claude Cowork.

---

**Version**: 1.0.0  
**Last Updated**: 2026-06-19
