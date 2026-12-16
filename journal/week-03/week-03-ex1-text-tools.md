[← Week 3 journal](week-03-journal.md)

# Week 3 notes - Exercise 1: Text tools

> Master grep (with -r, -i, -E), sed, awk, sort, uniq, cut, tr, xargs, wc.

Exercises: [Part B: `grep`, `tr`, `cut`, `wc`](../../weeks/week-03/week-03-exercises.md#part-b-grep-tr-cut-wc), [Part B2: regular expressions](../../weeks/week-03/week-03-exercises.md#part-b2-regular-expressions), [Part C: `sort` and `uniq`](../../weeks/week-03/week-03-exercises.md#part-c-sort-and-uniq), [Part D: `sed`](../../weeks/week-03/week-03-exercises.md#part-d-sed), [Part E: `awk`](../../weeks/week-03/week-03-exercises.md#part-e-awk), [Part F: `xargs`](../../weeks/week-03/week-03-exercises.md#part-f-xargs).

Run from `~/tmp/pipes-lab`. Check against the [solutions](../../weeks/week-03/week-03-solutions.md) afterwards.

## Part B: `grep`, `tr`, `cut`, `wc`

- [ ] B1. Show the lines of `notes.txt` that contain `linux`, ignoring case.

```bash

```

- [ ] B2. Show the matching lines of `todo` (any case) with their line numbers.

```bash

```

- [ ] B3. Count the lines of `notes.txt` that do **not** contain `todo` (any case).

```bash

```

- [ ] B4. Find the whole word `the` in `notes.txt`. Which line matches, and why not `The`?

```bash

```

- [ ] B5. Search `src` recursively for `TODO` and show file name and line number.

```bash

```

- [ ] B6. Repeat B5 for `.cs` files only, then list only the names of the files that contain `TODO`.

```bash

```

- [ ] B7. Count the lines in `src` that contain `TODO` or `FIXME`, any case (`-E`).

```bash

```

- [ ] B8. Extract only the status codes (`404` and `500`) from `app.log` with `-o`, and count how often each appears.

```bash

```

- [ ] B9. Show the first `ERROR` line with one line of context before and after it.

```bash

```

- [ ] B10. Count the requests that happened in the last ten minutes of the hour (times `10:50` to `10:59`) using an anchor.

```bash

```

- [ ] B11. Turn `hello world` into upper case with `tr`. Then delete all digits from `a1b2c3`, and squeeze `a   b    c` into single spaces.

```bash

```

- [ ] B12. Print the first and third column of `people.csv` with `cut`. Then print the log level (the second space-separated field) of the first two lines of `app.log`.

```bash

```

- [ ] B13. Show the line, word and byte counts of `notes.txt` in one command.

```bash

```

- [ ] B14. Make a mixed file with `{ head -c 64 /dev/urandom; printf '\n==== secret42\n'; head -c 64 /dev/urandom; } > mixed.bin`. Show only the human-readable strings of it with `strings`, then keep only the line with two or more `=` characters.

```bash

```

- [ ] B15. From the line `==== secret42`, print only the text after the `=` characters, once with `grep -oP` and `\K`, once with `sed`.

```bash

```

- [ ] B16. Encode the text `hello linux` with `base64` and save it in `encoded.txt`. Then decode the file again with `base64 -d`.

```bash

```

- [ ] B17. Decode the base64 text `SGVsbG8gTGludXg=` without creating a file, using `echo` and a pipe. Why does `echo -n` matter when you encode?

```bash

```

- [ ] B18. With `tr`, rotate every letter of `Hello Linux` by 13 positions (ROT13), keeping the case. Then run the result through the same command again. What do you get, and why?

```bash

```

## Part B2: regular expressions

These drills cover Chapter 19. Use `grep` on the practice files. Start without `-E`, and add it only when the pattern needs an extended operator (`?`, `+`, `{ }`, `|`, `( )`), so you learn which ones need it.

- [ ] R1. The any character: show the lines of `notes.txt` that contain `t`, then any one character, then `e`. Why does `The quick brown fox` not match?

```bash

```

- [ ] R2. Run `grep -c '.' app.log` and `grep -c '\.' app.log`. Why are the counts so different?

```bash

```

- [ ] R3. Anchors: count the lines of `app.log` that end with `ms`. Which log level do they belong to, and why?

```bash

```

- [ ] R4. Bracket expressions: show the people in `people.csv` whose name starts with a letter from `A` to `D`.

```bash

```

- [ ] R5. Negation: show the lines of `notes.txt` that do **not** start with an upper case letter, using a bracket expression. How is this different from `grep -v '^[A-Z]'`?

```bash

```

- [ ] R6. POSIX character classes: repeat R4's idea with `[[:upper:]]` to show the lines of `notes.txt` that start with an upper case letter. Then show the lines that contain punctuation, and count the lines of `people.csv` that contain a digit.

```bash

```

- [ ] R7. The `?` quantifier: search `src` recursively for `TODO` followed by an optional colon and then a space, with one pattern.

```bash

```

- [ ] R8. The `*` quantifier: run `printf 'ac\nabc\nabbbc\nadc\n' | grep 'ab*c'`. Which lines match, and why `ac`? Then count the `ERROR` lines for `/api/users` with `.*`.

```bash

```

- [ ] R9. The `{ }` quantifier: count the requests in `app.log` that took 1000 ms or more, by matching a four-digit duration.

```bash

```

- [ ] R10. Basic vs. extended: write R9 again without `-E`. Then compare `printf 'a|b\nab\na\n' | grep 'a|b'` with the same command using `grep -E`.

```bash

```

- [ ] R11. Alternation and groups: count the requests in `app.log` to `/api/items` or `/api/orders` that have a numeric ID, with one pattern.

```bash

```

- [ ] R12. Putting it together: from `printf '555-1234\n5551234\n555-12345\n(555) 123-4567\n12-3456\n'`, keep only the lines that are exactly three digits, a dash and four digits.

```bash

```

## Part C: `sort` and `uniq`

- [ ] C1. Sort `notes.txt` alphabetically. Which lines come first, and where do the lines starting with a lower case letter go?

```bash

```

- [ ] C2. Sort the numbers `10`, `9` and `100` with a plain `sort`, then with `sort -n`. Why do they differ?

```bash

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
