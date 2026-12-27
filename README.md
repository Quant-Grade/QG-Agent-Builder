# Agent Builder

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Engineering agents

Agent Builder extends Agent Foundation with a way to run small engineering checks and return evidence to the calling agent. I wanted a reviewer to tell a failed observation apart from a failed process.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/QG-Agent-Builder/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/QG-Agent-Builder/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/builder-agent.md)

## What counts as a successful probe?

Limiting output keeps an automated check manageable. It also creates a failure case. A partial report can preserve a reassuring last line while losing the context needed to trust it.

![Request → Probe → Capture → Review. Exit code zero. Output truncated. Withhold acceptance.](docs/decision.svg)

**Implemented extension · recorded results only.** The design notes describe the wider project. The public exercise isolates one behavior with sample data. Operational inputs and the wider implementation stay private.

The builder extends an agent with a small Python execution step. It gives the caller a record of which script ran, the outcome, elapsed time and captured output. That distinction matters when an agent can finish writing a report about a test that never reached its last assertion.

## From request to evidence

The backend checks the active turn and resolves the requested script against the workspace. The runner selects an interpreter and prepares a filtered environment. The return record distinguishes a completed process, an execution error and a time limit. A consumer should check the requested assertion as well as the exit status.

The documentation preserves a useful pair of trials. A decimal check completed normally. A thirty-second wait ran against a five-second budget and timed out. The surrounding agent recorded both turns. A dashboard that counts committed turns would show two successes while the engineering result contains only one successful check.

<details>
<summary>Inspect the responsibilities</summary>

- **Request** · The source checks the active turn, script location and allowed argument shape.
- **Process** · The runner records elapsed time, exit status and whether output was shortened.
- **Consumer** · A successful probe needs a completed process, the expected exit code and its assertion marker.

</details>

## What the budget covers

The source separates output clipping from process termination. Clipping limits the saved excerpt. It does not cap all memory a process might use. A bounded call also makes no general promise about operating-system isolation. This example accepts recorded outcomes only and executes no supplied scripts.

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 7 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

![Complete report — Accepted](art/first.svg)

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

**Look closer.** In the truncated case, the requested line survives. Compare its result with the earlier complete report and with evidence from a different build.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

The original runner depends on Agent Foundation for the identity and turn that own the work.

**Continue to [Agent Foundation](https://github.com/Quant-Grade/QG-Agent-Foundation)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
