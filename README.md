# Agent Builder

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Autonomous engineering agent extension

A build exits cleanly after printing half of its report. The process finished. The evidence needed to accept the change never arrived.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Agent-Builder/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Agent-Builder/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/builder-agent.md)

![Complete report — Accepted](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Compare a complete run with a truncated report that still contains the success line. The evidence must come from the requested build and fit inside the time budget.

![Truncated — Incomplete](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Complete report | Accepted |
| Truncated | Incomplete |
| Old evidence | Review proof |
| Over budget | Timeout |
| Failed exit | Failed process |
| Double claim | Review proof |
| Empty output | Review proof |

The public reviewer consumes recorded results. It never launches commands or accepts arbitrary code.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "build": "B7",
  "exit_code": 0,
  "elapsed_ms": 818,
  "clipped": false,
  "lines": [
    "PASS B7 rows=12"
  ]
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## The test ended. Did it pass?

The builder extends an agent with a small Python execution step. It gives the caller a record of which script ran, the outcome, elapsed time and captured output. That distinction matters when an agent can finish writing a report about a test that never reached its last assertion.

## From request to evidence

The backend checks the active turn and resolves the requested script against the workspace. The runner selects an interpreter and prepares a filtered environment. The return record distinguishes a completed process, an execution error and a time limit. A consumer should check the requested assertion as well as the exit status.

The documentation preserves a useful pair of trials. A decimal check completed normally. A thirty-second wait ran against a five-second budget and timed out. The surrounding agent recorded both turns. A dashboard that counts committed turns would show two successes while the engineering result contains only one successful check.

| Component | What to check |
| --- | --- |
| **Request** | The source checks the active turn, script location and allowed argument shape. |
| **Process** | The runner records elapsed time, exit status and whether output was shortened. |
| **Consumer** | A successful probe needs a completed process, the expected exit code and its assertion marker. |

## What the budget covers

The source separates output clipping from process termination. Clipping limits the saved excerpt. It does not cap all memory a process might use. A bounded call also makes no general promise about operating-system isolation. This example accepts recorded outcomes only and executes no supplied scripts.
