---
description: Ship the current work - test, review the diff, commit, push and open a pull request.
argument-hint: [optional note for the PR]
---

Ship the current work, in this order. Stop and tell me if any step fails.

1. Run the tests: `pytest -q`. If anything fails, STOP and show me the failures. Do not commit red.
2. Show `git status` and a short summary of the diff: which files changed and why.
3. Draft a commit message: a short subject line (what changed), then a body (why). Show it to me
   and WAIT for my approval or edits.
4. After I approve: commit. If this repo has no remote yet, stop here and tell me the commit is done.
   Otherwise push the current branch (`git push -u origin HEAD`).
5. Open a pull request with `gh pr create`. Title = the commit subject. Body = what changed, why,
   and the test result. Include this note if I gave one: $ARGUMENTS
6. Print the PR link.

Never force-push, never push to `main` directly, and never skip the tests.

<!--
CUSTOM SLASH COMMAND (Module 5). You already know how to commit, push and open a PR.
The point is to package your routine ONCE so it runs the same safe way every time:
tests first, human approval before the commit, never straight to main.
-->
