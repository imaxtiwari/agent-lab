# Ansh Terminal Cheat Sheet

You are not coding. You are managing a team. Terminal is just the control room.

## 1. Start of session, every time

Open Terminal on Mac: Cmd + Space, type Terminal, Enter.

Then type these one line at a time, Enter after each:

    cd ~/agent-lab
    git pull
    cp term/agents ~/bin/agents
    export AGENTS_REPO=imaxtiwari/pf-copilot
    agents

What each does:
- cd ~/agent-lab: go to the control room folder.
- git pull: get latest updates from Milo.
- cp term/agents ~/bin/agents: install latest agents command.
- export AGENTS_REPO=...: choose which project the team works on.
- agents: see issues, pull requests, runs.

Change project: change only the export line. Example agent-lab itself:
    export AGENTS_REPO=imaxtiwari/agent-lab

Note: export lasts only for this terminal window. New window, run it again. That is why sessions feel reset.

## 2. See what is happening

    agents

Green tick: done, passed.
Yellow dot: running now.
Red cross: failed. Screenshot it to Milo.

## 3. Give a new task

    agents new "your task in plain English"

Use straight quotes, typed on keyboard. Do not paste curly quotes from chat apps. Curly quote at end makes terminal wait forever. If stuck waiting, press Ctrl + C and retype.

Good tasks name the output:
- "Add tests for the login page"
- "Fix the bug where totals show wrong percentage"
- "Write README section on how to run locally"

Broad tasks like "understand whole project" still work, triage just cannot route them.

## 4. Approve who does it

Wait about 1 minute. Triage comment suggests a persona.

    agents view 5

Replace 5 with issue number. Shows issue plus all comments.

Then send it:
    agents go 5 kabir

Personas:
- kabir: Coder, normal tasks. Cheapest.
- jacob: Senior Coder, hard or broad tasks.
- tara: Tester, tests only.
- dev: Docs, writing only.
- priya: Planner, reads and plans, cannot edit code. Reply is a comment.
- sara: Second Opinion, reviews, cannot edit code.
- rohan: Reviewer, strict review, cannot edit code.

If nothing starts in 2 minutes, trigger dropped. Run agents go again. Harmless.

## 5. Watch them work

    agents watch

Pick the running line with arrow keys, Enter.
Or just run agents again every few minutes.

You can close terminal and laptop. Work runs in cloud. Nothing merges without you.

## 6. Review and merge

When a pull request appears in agents:

    agents pr 8

Shows code changes. Replace 8 with PR number. You do not need to understand every line. Check title, check CI green tick in agents, ask Milo or Sara if unsure.

Merge only when CI is green:
    agents merge 8

This approves, merges, deletes branch.

Close a finished issue:
    agents close 5

## 7. Add team to a new project

One time per project. Tell Milo the repo name first, Milo prepares files and you install the OpenCode app on that repo when asked. Then:

    cd ~/agent-lab
    python3 infra/sync-secrets.py imaxtiwari/REPO-NAME

This copies keys from Azure to GitHub by itself. Never paste keys by hand. Never paste a token in chat. If a token ever appears in chat, tell Milo at once, it must be regenerated.

## 8. When something breaks

- Stuck waiting, prompt looks odd: Ctrl + C, retype with straight quotes.
- command not found: agents: run section 1 again.
- HTTP 401: login expired. Run: gh auth login, choose GitHub.com, HTTPS, web browser.
- Network errors: wait, run git pull again. Nothing is broken.
- Red cross run: screenshot to Milo. Do not keep retrying blindly.
- Paste glitch showing [200~ : Ctrl + C, type lines manually, short lines.

## 9. Golden rules

1. One line at a time, Enter, wait for prompt to return.
2. Straight quotes only.
3. Never paste secrets or tokens in chat.
4. Nothing merges without your agents merge.
5. Screenshot errors to Milo instead of guessing.
