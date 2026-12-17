# Phase 2: Azure workers and parallel agents

Phase 1 proved the loop on GitHub-hosted runners: issue, /oc, Kimi writes,
Astra reviews, CI tests, human approves and merges. Phase 2 makes it scale
and makes cost visible. Nothing in Phase 2 changes the human gate.

## What Phase 2 adds

1. Parallel agents. Several issues run at once, one branch and one PR each.
   GitHub-hosted runners already allow this; the cap is review capacity, not
   compute. Start at 3 parallel, raise only when review keeps up.
2. LiteLLM proxy on Azure Container Apps. One doorway for every model:
   Kimi for volume coding, Astra for planner, reviewer and escalation,
   Sol later in the planner seat when a key exists. Per-key daily and
   monthly budget caps, per-request cost logging, one place to rotate keys.
3. Self-hosted runners on Azure Container Apps Jobs, ephemeral, scale to
   zero. Compute bills Microsoft credits instead of GitHub minutes, jobs can
   run longer and heavier than hosted runners allow.
4. Reviewer reads the issue. The Phase 1 reviewer judged from the PR
   description because gh was not set up in the runner. Phase 2 runner image
   ships gh authenticated with a repo-scoped token.
5. Escalation rule. Kimi fails the same tests twice on one PR, the task
   escalates to Astra with the failure context. Never Astra in a loop.
6. Per-PR log. Model, tokens, cost, wall time, review minutes, outcome.
   One line per PR in docs/pr-log.md, filled at merge time.

## Routing (locked 2026-12-17)

- Kimi K2.7 Code: volume coding, about 80 percent of tokens
- Astra: planner, reviewer, escalation, called by name only until Sol exists
- Sol: planner and reviewer seat when a key arrives, a quarter of Astra burn
- Terra: fallback only if Kimi is down or rate limited
- Luna: commit messages, summaries, classification

## Order of work

1. LiteLLM proxy deployed, budget caps set, OpenCode pointed at it
2. Runner image built, Container Apps Job with GitHub runner scaler
3. Workflows moved to self-hosted label, hosted kept as fallback
4. Parallel test: 3 issues at once, 3 PRs, review all three
5. Escalation and PR log switched on

## Open checks

- Azure credit balance, milestone and expiry (expired credits convert to
  pay-as-you-go; set a budget alert before Phase 2 spend starts)
- Region: Central India, matching the existing Astra proxy
- Whether the existing Astra proxy already serves Sol or Terra models
