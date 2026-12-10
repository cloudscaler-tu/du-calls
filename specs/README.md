# Design plans

A new feature or a new interface gets a short design plan here, before it is built. Small changes don't need one: the ticket and its tests are enough.

One folder per ticket: `specs/<KEY>-<n>-<short-name>/plan.md`, for example `specs/DU-123-call-scope/plan.md`. The plan is reviewed in the same pull request as the code.

## What a plan contains

1. **Purpose.** The problem in two or three sentences, and the ticket it belongs to.
2. **Design.** Components, data flow, and the interfaces it touches, with links to their FD and TD in Confluence.
3. **Decisions.** Each choice made, the alternative, and why it lost.
4. **Risks and open points.**
5. **Test approach.** Which behaviour the tests prove.

## Style

Write for an engineer who joins the project next year: plain language, one or two pages, no working notes. Update the plan if the design changes before merge. After merge, the interface's TD in Confluence is the living document; the plan records why the change was made.
