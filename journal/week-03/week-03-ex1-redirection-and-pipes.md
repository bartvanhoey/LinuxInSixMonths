[← Week 3 journal](week-03-journal.md)

# Week 3 notes - Exercise 1: Redirection and pipes

> Learn redirection and pipes (>, >>, 2>&1, |, tee) and process substitution.

Exercises: [Part A: redirection and pipes](../../weeks/week-03/week-03-exercises.md#part-a-redirection-and-pipes), [Part H: process substitution](../../weeks/week-03/week-03-exercises.md#part-h-process-substitution).

Run from `~/tmp/pipes-lab`. Check against the [solutions](../../weeks/week-03/week-03-solutions.md) afterwards.

## Part A: redirection and pipes

- [ ] A1. `date` to `out.txt`, then append `hostname`.

```bash

```

- [ ] A2. Only the error of `ls /nonexistent` to `err.txt`.

```bash

```

- [ ] A3. stdout to `out.txt` and stderr to `err.txt` in one command. What is in each file?

```bash

```

- [ ] A4. Both streams to one file, with `2>&1` and with `&>`.

```bash

```

- [ ] A5. Count the `.conf` files under `/etc` without the permission-denied noise.

```bash

```

- [ ] A6. `tee bins.txt` in the middle of a pipeline, then `tee -a`.

```bash

```

- [ ] A7. Count words with a here-string.

```bash

```

- [ ] A8. `wc -l app.log` vs `wc -l < app.log`: what differs, and why?

```bash

```

- [ ] A9. `sort n2.txt > n2.txt`: what happens, and how to sort in place safely?

```bash

```

**Write down:** why `2>&1 > file` and `> file 2>&1` differ.

_Answer._

## Part H: process substitution

Done in Session 4, after the text tools (Parts B–F) and log analysis (Part G).

- [ ] H1. Use `diff <(...) <(...)` to compare the sorted names of `people.csv` (without header) with the sorted lines of `notes.txt`. Why can you not use `|` here?

```bash

```

- [ ] H2. Count the `ERROR` lines with `wc -l <(grep ERROR app.log)`. What name does `wc` print, and why?

```bash

```

- [ ] H3. Use `comm -12` with two process substitutions to list the API areas (`/api/items`, ...) that appear in both the log and the list `/api/items` and `/api/zzz`.

```bash

```

- [ ] H4. Count the `ERROR` lines with a counter in a `while read` loop fed by a pipe. Print the counter after the loop. Is it right?

```bash

```

- [ ] H5. Repeat H4, feeding the loop with `< <(grep ERROR app.log)`. Explain the difference.

```bash

```

- [ ] H6. Print the level and the duration side by side with `paste <(...) <(...)` for the first three lines.

```bash

```
