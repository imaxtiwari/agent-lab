# agent-lab

Multi-agent coding setup by Ansh Tiwari, founder of NevUp.

Phase 1 proves one loop: comment /oc on an issue, an OpenCode agent works on a new branch in GitHub Actions, opens a pull request, and Ansh reviews it on his machine. Agents never merge their own work.

## Rules
- One task, one branch, one pull request.
- Draft pull requests only, human review is the gate.
- No secrets in code, issues, or pull requests. API keys live in GitHub Actions secrets only.
- Every change ships with a test, or says plainly why it cannot.
