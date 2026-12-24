"""Triage a new issue with Microsoft Decision 1.1 and post a routing suggestion.

Runs in GitHub Actions on issue open. Suggests a persona, never triggers
an agent itself. The human approves by commenting the suggested /oc line.
"""
import json
import os
import subprocess
import sys
import urllib.request

ENDPOINT = "https://compass-codex-fdry.services.ai.azure.com/providers/microsoft/v1/systemone"
DEPLOYMENT = "decision-1-1"

PERSONAS = {
    "coder": "Routine coding task with clear acceptance criteria. Default coder on Kimi K2.7, plain /oc.",
    "senior_coder": "Hard coding task, tricky logic, or a retry after a failed attempt. Senior coder on Kimi K3.1 Pro, /oc @senior-coder.",
    "tester": "Writing or extending tests only, no source changes. Tester on DeepSeek Flash, /oc @tester.",
    "docs": "Documentation, README or docstrings only, no behaviour change. Docs on DeepSeek Flash, /oc @docs.",
    "planner": "Needs planning or architecture decisions before any code. Planner on Astra, /oc @planner.",
    "cannot_tell": "Not enough information to route confidently. A human should decide.",
}

COMMANDS = {
    "coder": "/oc fix this issue. Follow AGENTS.md and open a pull request.",
    "senior_coder": "/oc @senior-coder fix this issue. Follow AGENTS.md and open a pull request.",
    "tester": "/oc @tester fix this issue. Follow AGENTS.md and open a pull request.",
    "docs": "/oc @docs fix this issue. Follow AGENTS.md and open a pull request.",
    "planner": "/oc @planner break this issue into steps with acceptance criteria.",
}


def decide(title: str, body: str) -> dict:
    payload = {
        "model": DEPLOYMENT,
        "state": {"issue_title": title, "issue_body": body[:6000]},
        "questions": {
            "route": {
                "type": "choice",
                "instructions": "Which agent persona should handle this GitHub issue?",
                "criteria": PERSONAS,
            },
            "difficulty": {
                "type": "score",
                "instructions": "How difficult is this task for a coding agent?",
                "criteria": ["trivial", "easy", "medium", "hard", "very hard"],
            },
        },
    }
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode(),
        headers={
            "Content-Type": "application/json",
            "api-key": os.environ["AZURE_DECISION_API_KEY"],
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())


def main() -> int:
    title = os.environ.get("ISSUE_TITLE", "")
    body = os.environ.get("ISSUE_BODY", "")
    issue = os.environ["ISSUE_NUMBER"]
    try:
        result = decide(title, body)
    except Exception as exc:  # triage must never block the issue
        print(f"triage call failed: {exc}", file=sys.stderr)
        return 0
    answers = result.get("answers", {})
    route = answers.get("route", {})
    choice = route.get("choice", "cannot_tell")
    probs = route.get("probabilities", {})
    confidence = probs.get(choice)
    difficulty = answers.get("difficulty", {}).get("score")
    lines = ["**Triage suggestion** (Microsoft Decision 1.1, routing only, nothing triggered)"]
    lines.append(f"- Suggested persona: **{choice}**" + (f" ({confidence:.0%} confidence)" if isinstance(confidence, (int, float)) else ""))
    if isinstance(difficulty, (int, float)):
        lines.append(f"- Difficulty score: {difficulty:.1f} of 4")
    if choice in COMMANDS:
        lines.append("- To approve, comment:")
        lines.append(f"  `{COMMANDS[choice]}`")
    else:
        lines.append("- Not confident enough to route. Your call, Ansh.")
    comment = "\n".join(lines)
    subprocess.run(
        ["gh", "issue", "comment", issue, "--body", comment],
        check=False,
        env={**os.environ},
    )
    print(comment)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
