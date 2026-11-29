# Agentic Infrastructure Experiments

Small, falsifiable experiments around agent workflow diagnostics, independent evidence review, multi-agent authority and compute cost per accepted task.

| Module | Current artifact | Claim boundary |
|---|---|---|
| Read-only diagnostic | JSON workflow linter | Reviews declarations only |
| Independent evidence review | Packet completeness rubric | No insurance, certification or control-effectiveness decision |
| Multi-agent authority | Tested implementation in AgentAssure | Local SQLite reference |
| Compute measurement | Cost-per-accepted-task calculator | Only recorded workload costs |
| Events | Public-source roundtable programme | No private forecasts or confidential sources |

## Run
```bash
python3 -m unittest discover -s tests -v
python3 -m workflow_diagnostic.cli examples/workflow.json
python3 measure.py examples/attempts.json
```
Everything uses Python's standard library. Sample data are synthetic. See `docs/INTERVIEW_PLAN.md` for validation gates.
