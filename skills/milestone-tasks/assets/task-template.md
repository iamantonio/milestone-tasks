# m<N>-<NN>: <title>

**Status:** todo | in progress | done | blocked
**Depends on:** <task ids, or none>

## Goal
One paragraph: what exists after this task that didn't before.

## Context
Design decisions that apply (link sections of the design doc), and facts from earlier tasks it relies on (link progress entries).

## Scope
Files and folders this task may create or change, including its tests and any existing test that expects the old behavior. What is explicitly out of scope.

## Inputs / outputs
What it reads, what it produces (files, commands, data), with paths.

## Acceptance criteria
A checklist the reviewer can verify: commands that must run, tests that must pass, numbers to report.

- [ ] New test `<file and test name>` fails before the change for the expected reason, and passes after it. <Or: no new test, because this is docs | configuration | a refactor that keeps behavior | code without a test runner.>
- [ ] `<the project's full test command>` passes, except for failures that were already there before the task or that the user accepted, each listed by name in the progress entry.
- [ ] `<another command>` -> <expected result>

## Review focus
The specific things most likely to go wrong in this task.
