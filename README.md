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


## How the modules fit

The diagnostic identifies declared control gaps without changing a workflow. The evidence rubric tests whether the resulting records are complete enough for a named reviewer. The authority experiment tests bounded delegation across manager and worker agents. The measurement module compares configurations using cost per accepted task rather than token price alone. Each module can fail independently; none is evidence that the others work.

## Input and output contracts

- Diagnostic input: a JSON workflow declaration with actors, tools, credentials, approvals, dispatch and recovery paths.
- Diagnostic output: findings with rule identifier, severity, evidence field and remediation reference.
- Evidence-review input: a synthetic or redacted packet with provenance labels.
- Measurement input: frozen workload attempts, charges, review time and acceptance decisions.
- Measurement output: denominator-aware cost, latency and acceptance summaries with missing-data flags.

## Validation standard

Public results must follow the continuation and stop criteria in `docs/INTERVIEW_PLAN.md`, now published as the repository's validation protocol. Interviews or synthetic runs do not establish production safety, certification, insurance suitability or general performance.

## Relationship to AgentAssure

This repository contains independent diagnostics and measurement experiments. The executable authority and reconciliation reference lives in [AgentAssure](https://github.com/agentzeta/agent-assure). The separation allows a read-only reviewer to assess declarations without holding dispatch credentials.

## Contact

Arifa Khan · frontierstack@proton.me
