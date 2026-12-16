[← Week 3 journal](week-03-journal.md)

# Week 3 notes - Exercise 1: Redirection and pipes

> Learn redirection and pipes (>, >>, 2>&1, |, tee) and process substitution.

Exercises: [Part A: redirection and pipes](../../weeks/week-03/week-03-exercises.md#part-a-redirection-and-pipes), [Part H: process substitution](../../weeks/week-03/week-03-exercises.md#part-h-process-substitution).

Run from `~/tmp/pipes-lab`. Check against the [solutions](../../weeks/week-03/week-03-solutions.md) afterwards.

## Part A: redirection and pipes

- [x] A1. Write the output of `date` to `out.txt`, then append the output of `hostname`. Show the file.

```bash
date > out.txt
hostname >> out.txt
cat out.txt
```

- [x] A2. Run `ls /nonexistent` and send only the error message to `err.txt`. Check that nothing appeared on the screen.

```bash
ls /nonexistent 2> err.txt
cat err.txt
```

- [ ] A3. Run `ls /nonexistent /tmp` so that stdout goes to `out.txt` and stderr goes to `err.txt`, in one command. What is in each file?

```bash

```

- [ ] A4. Send both streams of the same command to one file, once with `2>&1` and once with `&>`.

```bash

```

- [ ] A5. Count the `.conf` files under `/etc` without the permission-denied noise.

```bash

```

- [ ] A6. Run `ls /usr/bin | tee bins.txt | wc -l`. How many lines went into `bins.txt`? Then use `tee -a` to add a line to it.

```bash

```

- [ ] A7. Count the words in the text `one two three` with a here-string.

```bash

```

- [ ] A8. Compare `wc -l app.log` with `wc -l < app.log`. What differs, and why?

```bash

```

- [ ] A9. Copy `notes.txt` to `n2.txt`, then run `sort n2.txt > n2.txt`. What is in `n2.txt` afterwards, and why? How do you sort a file in place safely?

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
