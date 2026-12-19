[← Exercise 2: Text tools](week-03-ex2-text-tools.md)

# Week 3 notes - Exercise 2c: `sort`, `sed`, `awk`, `xargs`

> Master grep (with -r, -i, -E), sed, awk, sort, uniq, cut, tr, xargs, wc.

Exercises: [Part C: `sort` and `uniq`](../../weeks/week-03/week-03-exercises.md#part-c-sort-and-uniq), [Part D: `sed`](../../weeks/week-03/week-03-exercises.md#part-d-sed), [Part E: `awk`](../../weeks/week-03/week-03-exercises.md#part-e-awk), [Part F: `xargs`](../../weeks/week-03/week-03-exercises.md#part-f-xargs).

Run from `~/tmp/pipes-lab`. Check against the [solutions](../../weeks/week-03/week-03-solutions.md) afterwards.

## Part C: `sort` and `uniq`

- [x] C1. Sort `notes.txt` alphabetically. Which lines come first, and where do the lines starting with a lower case letter go?

```bash
sort notes.txt
# Linux is fun
# Pipes connect commands
# TODO: learn awk
# The quick brown fox
# linux is everywhere
# the end
# todo: learn sed

# the upper case lines come first, the lower case lines go to the end as their own sorted group
# the locale here is C.UTF-8 (check with: locale | grep COLLATE), which sorts by character code
# A-Z are 65-90 and a-z are 97-122, so every upper case letter comes before every lower case letter
# TODO comes before The because the second letters decide: O (79) is lower than h (104)
# in a locale like en_US.UTF-8 upper and lower case are mixed, so linux and Linux end up together:
LC_ALL=en_US.UTF-8 sort notes.txt
# linux is everywhere
# Linux is fun
# Pipes connect commands
# the end
# The quick brown fox
# TODO: learn awk
# todo: learn sed

# LC_ALL=C sort always gives the character code order, whatever the locale: use it in scripts
# sort -f folds lower case to upper case before comparing, so it mixes them like en_US.UTF-8 does
```

- [x] C2. Sort the numbers `10`, `9` and `100` with a plain `sort`, then with `sort -n`. Why do they differ?

```bash
printf '10\n9\n100\n' | sort
# 10
# 100
# 9

printf '10\n9\n100\n' | sort -n
# 9
# 10
# 100

# plain sort compares the lines as text, character by character, like words in a dictionary
# 10 and 100 start with 1, which comes before 9, so both go first, whatever their size
# 10 comes before 100 because it is a prefix of 100: the shorter one comes first, like cat before cats
# -n reads each line as a number, so 9 < 10 < 100
# add -r for largest first: sort -nr gives 100, 10, 9
```

- [ ] C3. Skip the header of `people.csv` and show the best-paid person by sorting on the fourth field.

```bash

```

- [ ] C4. From the lines `a`, `b`, `a` (use `printf`), show unique lines with `sort -u`, then count them with `sort | uniq -c`, and show only the duplicated one with `uniq -d`.

```bash

```

- [ ] C5. Run `uniq` on the same input without sorting first. What changes?

```bash

```

- [ ] C6. Count how many log lines there are per level (`INFO`, `WARN`, `ERROR`), most frequent first.

```bash

```

- [ ] C7. Sort the sizes `1K`, `1G` and `1M` from largest to smallest with `sort -h`.

```bash

```

- [ ] C8. From the lines `a`, `b`, `a`, `c` (use `printf`), show only the lines that occur exactly once. Why is the `sort` needed before `uniq -u`?

```bash

```

**Write down:** why `uniq` without `sort` can give wrong counts.

_Answer._

## Part D: `sed`

- [ ] D1. Replace `linux` with `Linux` in the second line of `notes.txt` and print the result (do not change the file).

```bash

```

- [ ] D2. Replace every `o` with `0` in the first line (the `g` flag).

```bash

```

- [ ] D3. Print only lines 2 to 4 of `notes.txt`.

```bash

```

- [ ] D4. Show `notes.txt` without the lines that contain `TODO`. Is `todo` removed too?

```bash

```

- [ ] D5. Copy `notes.txt` to `n3.txt`. Replace `fun` with `great` **in place**, keeping a backup, and use `diff` to see the change.

```bash

```

- [ ] D6. In `app.log`, put a space between each duration number and `ms` (`187ms` becomes `187 ms`) using `-E` and a back-reference. Show the first line.

```bash

```

- [ ] D7. Normalise the endpoints so `/api/items/7` and `/api/items/12` both become `/api/items/ID` (also for `orders` and `users`), then count the requests per endpoint.

```bash

```

- [ ] D8. Print only the `ERROR` lines of the log with `sed -n`.

```bash

```

## Part E: `awk`

- [ ] E1. Count the log lines per level with `awk` and `uniq -c`.

```bash

```

- [ ] E2. Print the name and salary of the first two people in `people.csv`, without the header.

```bash

```

- [ ] E3. Add up the salaries and print the total and the average.

```bash

```

- [ ] E4. Count the people per team with an associative array.

```bash

```

- [ ] E5. Sum the salaries per team.

```bash

```

- [ ] E6. Print the log lines with a duration over 1500 ms. Why does `$6+0 > 1500` work although `$6` looks like `1585ms`?

```bash

```

- [ ] E7. Count the `ERROR` lines that took longer than 1000 ms.

```bash

```

- [ ] E8. Print `start` before and `<N> lines` after the input, using `BEGIN` and `END`. What is `NR` in the `END` block?

```bash

```

- [ ] E9. Show how many log lines have each number of fields (`NF`). Why do they differ?

```bash

```

## Part F: `xargs`

- [ ] F1. Count the lines of all `.cs` files under `src` with `find | xargs wc -l`.

```bash

```

- [ ] F2. Print the words `a b c` one per line with `xargs -n 1`.

```bash

```

- [ ] F3. Run `echo file:{}` for every `.cs` file with `xargs -I{}`.

```bash

```

- [ ] F4. Create a file named `my file.txt`. Show that `find . -name 'my*' | xargs ls` fails, then fix it with `-print0` and `-0`. Remove the file again.

```bash

```

- [ ] F5. Do the same job as F1 with `find ... -exec wc -l {} +`. When would you still prefer `xargs`?

```bash

```

**Write down:** when you would pick `sed`, when `awk`, and when `cut` for the same job.

_Answer._
