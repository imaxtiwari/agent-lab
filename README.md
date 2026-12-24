# agent-lab

Multi-agent coding setup by Ansh Tiwari, founder of NevUp.

Phase 1 proves one loop: comment /oc on an issue, an OpenCode agent works on a new branch in GitHub Actions, opens a pull request, and Ansh reviews it on his machine. Agents never merge their own work.

## Rules
- One task, one branch, one pull request.
- Draft pull requests only, human review is the gate.
- No secrets in code, issues, or pull requests. API keys live in GitHub Actions secrets only.
- Every change ships with a test, or says plainly why it cannot.

## Agent personas

Comment `/oc` on an issue to use the default agent, or `/oc @persona` to route to a specific one.

| Persona | Model | How to call |
|---------|-------|-------------|
| `kabir` (default) | Kimi K2.7 Code (Azure) | `/oc` or `/oc @kabir` |
| `jacob` | Kimi K3.1 Pro (Azure) | `/oc @jacob` |
| `sara` | Grok 4.7 (Azure) | `/oc @sara` |
| `tara` | DeepSeek V4.1 Flash (Azure) | `/oc @tara` |
| `dev` | DeepSeek V4.1 Flash (Azure) | `/oc @dev` |
| `priya` | GPT-6 Astra (Azure proxy) | `/oc @priya` |
| `rohan` | GPT-6 Astra (Azure proxy) | `/oc @rohan` |

- **kabir** — Coder. Routine issues with clear acceptance criteria; the default.
- **jacob** — Senior Coder. Hard issues and escalation when Kabir fails tests twice.
- **sara** — Second Opinion. Cross-family reviewer for PRs written by Kimi models.
- **tara** — Tester. Writes and extends tests only, never changes source code.
- **dev** — Docs. READMEs, docstrings, and usage examples only; never changes behaviour.
- **priya** — Planner. Breaks big tasks into ordered steps with acceptance criteria; no code.
- **rohan** — Reviewer. Reviews important pull requests with fresh eyes.
