# Multi-agent authority reference

The executable manager/worker implementation lives in `agentzeta/agent-assure` as `GovernedEngine` and `multi_agent_demo.py`. This repository treats it as the shared technical component rather than maintaining a divergent copy.

Test proposition: two agents acting for one principal must not each receive the full principal-level capacity. Aggregate reservation occurs before dispatch, and a concurrency test checks that two simultaneous requests cannot exceed the shared cap.
