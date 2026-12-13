[← Week 3 - Pipes and text tools](../../weeks/week-03/week-03-pipes-and-text-tools.md)

# Week 3 - Pipes and text tools: notes

**Status:** started

## Reading notes

- [Chapter 6: Redirection](week-03-ch06-redirection.md)
- [Chapter 7: Seeing the World as the Shell Sees It](week-03-ch07-expansion-and-quoting.md)
- [Chapter 19: Regular Expressions](week-03-ch19-regular-expressions.md)
- [Chapter 20: Text Processing](week-03-ch20-text-processing.md)
- [awk (from `man awk`)](week-03-awk.md)

## Exercise 1

> Master grep (with -r, -i, -E), sed, awk, sort, uniq, cut, tr, xargs, wc.

Exercises: [Part B: `grep`, `tr`, `cut`, `wc`](../../weeks/week-03/week-03-exercises.md#part-b-grep-tr-cut-wc), [Part B2: regular expressions](../../weeks/week-03/week-03-exercises.md#part-b2-regular-expressions), [Part C: `sort` and `uniq`](../../weeks/week-03/week-03-exercises.md#part-c-sort-and-uniq), [Part D: `sed`](../../weeks/week-03/week-03-exercises.md#part-d-sed), [Part E: `awk`](../../weeks/week-03/week-03-exercises.md#part-e-awk), [Part F: `xargs`](../../weeks/week-03/week-03-exercises.md#part-f-xargs).

## Exercise 2

> Analyse an ASP.NET Core log file: top 10 error messages, requests per minute, slowest endpoints.

Exercises: [Part G: log analysis](../../weeks/week-03/week-03-exercises.md#part-g-log-analysis).

## Exercise 3

> Learn redirection and pipes (>, >>, 2>&1, |, tee) and process substitution.

Exercises: [Part A: redirection and pipes](../../weeks/week-03/week-03-exercises.md#part-a-redirection-and-pipes), [Part H: process substitution](../../weeks/week-03/week-03-exercises.md#part-h-process-substitution).

## Exercise 4

> Bandit levels 13-20.

Not in the exercises file: see [Session 5 in the plan](../../weeks/week-03/week-03-plan.md#session-5-bandit-13-20-and-wrap-up-exercise-4--deliverable) and [bandit.md](../../overthewire/bandit.md).

## Deliverable

> A file of 15 useful one-liners, each with a one-line explanation.

_Write-up._

## Side notes

### SSH key login to my Raspberry Pi 5

I can log in to my Pi with just `ssh ubuntu-pi5`, with no password and no IP to remember. The alias comes from a `Host` entry in `~/.ssh/config`, and my public key sits in the Pi's `authorized_keys`.

Step by step: [SSH key login to my Raspberry Pi 5 with a `~/.ssh/config` host alias](ssh-key-login-to-ubuntu-pi5.md).
