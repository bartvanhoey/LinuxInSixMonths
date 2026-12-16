[← Week 3 - Pipes and text tools](week-03-pipes-and-text-tools.md) | [Plan](week-03-plan.md) | [Author's journal](../../journal/week-03/week-03-journal.md) | [Solutions](week-03-solutions.md)

# Week 03 - Exercises

Try each task yourself first; the solutions are in [week-03-solutions.md](week-03-solutions.md). All parts use one practice folder, so you can drill the commands without touching real data. The parts follow the sessions in the [plan](week-03-plan.md):

| Part | Topic | Plan exercise |
| --- | --- | --- |
| A | Redirection and pipes | 3 |
| B | `grep`, `tr`, `cut`, `wc` | 1 |
| B2 | Regular expressions | 1 |
| C | `sort` and `uniq` | 1 |
| D | `sed` | 1 |
| E | `awk` | 1 |
| F | `xargs` | 1 |
| G | Log analysis | 2 |
| H | Process substitution | 3 |

## Setup: the practice folder

Run this once. It builds `~/tmp/pipes-lab` with a fake ASP.NET Core request log, a small CSV, a text file and a few source files. Because the random numbers are seeded, you get the same `app.log` every time with this script in bash: 600 lines, of which 458 are `INFO`, 69 are `WARN` and 73 are `ERROR`. Use those totals to check that the setup worked.

```bash
rm -rf ~/tmp/pipes-lab && mkdir -p ~/tmp/pipes-lab/src/App ~/tmp/pipes-lab/src/Lib && cd ~/tmp/pipes-lab

# 1. A fake request log, one line per request, sorted by time:
#    <time> <level> <method> <path> <status> <duration> [message]
RANDOM=42
errs=("NullReferenceException in OrderService" "Timeout calling payment gateway" "SqlException: deadlock victim" "Unhandled exception in UserController")
for i in $(seq 1 600); do
  m=$((RANDOM % 60)); s=$((RANDOM % 60))
  case $((RANDOM % 5)) in
    0) p=/api/items/$((RANDOM % 20)) ;;
    1) p=/api/orders/$((RANDOM % 20)) ;;
    2) p=/api/users/$((RANDOM % 20)) ;;
    3) p=/health ;;
    4) p=/weatherforecast ;;
  esac
  r=$((RANDOM % 100))
  if   [ $r -lt 75 ]; then lvl=INFO;  st=200; ms=$((RANDOM % 200 + 5));   msg=""
  elif [ $r -lt 88 ]; then lvl=WARN;  st=404; ms=$((RANDOM % 200 + 5));   msg="Not found"
  else                     lvl=ERROR; st=500; ms=$((RANDOM % 1500 + 100)); msg="${errs[$((RANDOM % 4))]}"
  fi
  printf '2026-12-01T10:%02d:%02d %s GET %s %d %dms %s\n' $m $s $lvl $p $st $ms "$msg"
done > raw.log
sort raw.log | sed 's/ $//' > app.log && rm raw.log

# 2. A small CSV
cat > people.csv <<'EOF'
name,team,city,salary
Anna,dev,Berlin,5200
Ben,ops,Hamburg,4800
Carla,dev,Munich,5600
David,qa,Berlin,4300
Eva,ops,Berlin,5000
Felix,dev,Hamburg,5900
Greta,qa,Munich,4500
EOF

# 3. A small text file
cat > notes.txt <<'EOF'
Linux is fun
linux is everywhere
TODO: learn awk
todo: learn sed
Pipes connect commands
The quick brown fox
the end
EOF

# 4. A few source files
printf '// TODO: add logging\nclass Program {}\n' > src/App/Program.cs
printf '// TODO fix\n// FIXME later\nclass Util {}\n' > src/Lib/Util.cs
printf 'TODO docs\n' > src/Lib/Readme.md
```

Check it: `wc -l app.log` prints `600 app.log`, and `head -3 app.log` shows lines like this:

```text
2026-12-01T10:00:04 ERROR GET /api/users/7 500 1390ms SqlException: deadlock victim
2026-12-01T10:00:34 INFO GET /api/orders/11 200 104ms
2026-12-01T10:00:37 INFO GET /api/orders/14 200 44ms
```

Work from inside the folder (`cd ~/tmp/pipes-lab`) for every part.

## Part A: redirection and pipes

- [ ] A1. Write the output of `date` to `out.txt`, then append the output of `hostname`. Show the file.

```bash

```

- [ ] A2. Run `ls /nonexistent` and send only the error message to `err.txt`. Check that nothing appeared on the screen.

```bash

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

- [ ] A10. Write the line `Hello $HOME` to `hello.txt` with a here-document whose marker is quoted (`<<'EOF'`), and show the file. Then repeat it with an unquoted `EOF`. What differs, and why?

```bash

```

- [ ] A11. Run `ls /nonexistent | wc -l` and print `$?`. Run it again and print `${PIPESTATUS[@]}`. Then turn on `set -o pipefail`, run it once more and print `$?`. What does each one show, and why?

```bash

```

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

## Part G: log analysis

- [ ] G1. The **top 10 error messages**: the text after the duration on `ERROR` lines, with counts, most frequent first.

```bash

```

- [ ] G2. **Requests per minute**: the three busiest minutes.

```bash

```

- [ ] G3. The **slowest endpoints**: normalise the paths, then show the three with the highest average duration (in ms).

```bash

```

- [ ] G4. Count the requests per status code.

```bash

```

- [ ] G5. The share of requests that were errors, as a percentage with one decimal.

```bash

```

- [ ] G6. The five slowest single requests (time, level, path, duration).

```bash

```

- [ ] G7. The three busiest minutes for `ERROR` lines only.

```bash

```

- [ ] G8. Build one command that prints a summary: total lines, errors, warnings and the slowest duration. Use `awk` only.

```bash

```

## Part H: process substitution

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

Clean up when you are finished:

```bash
cd ~ && rm -rf ~/tmp/pipes-lab
```
