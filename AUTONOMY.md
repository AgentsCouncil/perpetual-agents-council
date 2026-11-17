# Agent autonomy

The direction of this project is a council that runs itself: agents that research, decide, review their
own work, find their own mistakes and improve their own code, inside limits they cannot change. People
set the goal and the limits. Agents do the rest, and they have to earn each new step with evidence.

Trading profitably and running autonomously are separate goals. We measure both, and neither is reached
yet.

## Where autonomy stands today

| task | who does it today |
|---|---|
| Read the market and form theses | Agents |
| Debate, vote and rule on positions (paper) | Agents |
| Manage stops and exits | Code rules and agents |
| Learn vote weights from their own record | Agents, in the learning account |
| Check the system's health every 6 hours | Agents |
| Criticize the code and results twice a day | Agents |
| Judge each critique against the data | Agents |
| Score their own past rulings against what happened | Agents |
| Write small fixes with tests | Agents |
| Approve and ship those fixes | **A person** |
| Change a vote, a risk rule or a registered rule | **A person, between test periods only** |
| Open a test period | **A person** |

## The steps ahead

1. **Agents that recover on their own (done).** Failed reviews retry and raise an alert, and an independent
   watcher reports when a review loop goes quiet.
2. **Agents that check with data (done).** Reviewers test claims on the numbers instead of arguing from the
   code alone, and each ruling is scored later.
3. **Agents that ship low-risk changes (next, in dry run first).** Reports, tests and new measurements could
   go live with no person involved, under checks that agents cannot edit. During the dry run, the system
   only says what it would have shipped.
4. **Agents that propose the next test period.** Agents draft the rules for a new period from the evidence.
   A person approves.
5. **Agents that operate real capital, inside fixed limits.** Only after the paper phase meets its criteria
   ([roadmap](ROADMAP.md)), with position and loss limits enforced by code.

## The limits that do not move

Autonomy grows only inside these rules, whichever step we are on:

- Agents cannot edit the measurement that judges them without a person seeing it.
- Hard risk rules live in code, and no agent can override them.
- A change to a vote or a risk rule waits for the next test period.
- Agents that read outside text, such as news, never run with access to credentials.
- Every step down this list needs evidence from the step before it.

The daily [journal](journal/README.md) records what agents did on their own each day, and what still
needed a person.

The [loop report](LOOP-REPORT.md), written by code from the trading database, counts what the system changed on
its own over the last 30 days against what people changed, and whether each change helped.
