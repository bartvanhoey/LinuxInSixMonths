[← Week 3 journal](week-03-journal.md)

# Week 3 notes - Exercise 2: Text tools

> Master grep (with -r, -i, -E), sed, awk, sort, uniq, cut, tr, xargs, wc.

Exercises: [Part B: `grep`, `tr`, `cut`, `wc`](../../weeks/week-03/week-03-exercises.md#part-b-grep-tr-cut-wc), [Part B2: regular expressions](../../weeks/week-03/week-03-exercises.md#part-b2-regular-expressions), [Part C: `sort` and `uniq`](../../weeks/week-03/week-03-exercises.md#part-c-sort-and-uniq), [Part D: `sed`](../../weeks/week-03/week-03-exercises.md#part-d-sed), [Part E: `awk`](../../weeks/week-03/week-03-exercises.md#part-e-awk), [Part F: `xargs`](../../weeks/week-03/week-03-exercises.md#part-f-xargs).

Run from `~/tmp/pipes-lab`. Check against the [solutions](../../weeks/week-03/week-03-solutions.md) afterwards.

## Part B: `grep`, `tr`, `cut`, `wc`

- [x] B1. Show the lines of `notes.txt` that contain `linux`, ignoring case.

```bash
grep -i linux notes.txt
# Linux is fun
# linux is everywhere

# grep prints every line that contains the pattern
# -i ignores case, so linux also matches Linux and LINUX
# without -i only the second line matches, because grep is case-sensitive by default
```

- [x] B2. Show the matching lines of `todo` (any case) with their line numbers.

```bash
grep -in todo notes.txt
# 3:TODO: learn awk
# 4:todo: learn sed

# -i ignores case, so todo also matches TODO
# -n puts the line number and a colon in front of each matching line
# -in is short for -i -n: single-letter options can be combined
```

- [x] B3. Count the lines of `notes.txt` that do **not** contain `todo` (any case).

```bash
grep -ivc todo notes.txt
# 5

# -v inverts the match: it selects the lines that do not contain todo
# -c prints the number of selected lines instead of the lines themselves
# without -i the result is 6, because TODO on line 3 would not count as a match
```

- [x] B4. Find the whole word `the` in `notes.txt`. Which line matches, and why not `The`?

```bash
grep -w the notes.txt
# the end

# -w matches whole words only: the match may not have a letter, digit or underscore directly before or after it
# The quick brown fox does not match, because grep is case-sensitive and T is not t
# with -iw both lines match
```

- [x] B5. Search `src` recursively for `TODO` and show file name and line number.

```bash
grep -rn 'TODO' src
# src/App/Program.cs:1:// TODO: add logging
# src/Lib/Util.cs:1:// TODO fix
# src/Lib/Readme.md:1:TODO docs

# -r searches every file in src and its subfolders
# -n adds the line number, so each result reads file:line:text
# grep adds the file name by itself with -r; use -h to hide it
# the order of the files can differ between runs: add | sort for a fixed order
```

- [x] B6. Repeat B5 for `.cs` files only, then list only the names of the files that contain `TODO`.

```bash
grep -rn --include='*.cs' 'TODO' src
# src/App/Program.cs:1:// TODO: add logging
# src/Lib/Util.cs:1:// TODO fix

grep -rl --include='*.cs' 'TODO' src
# src/App/Program.cs
# src/Lib/Util.cs

# --include='*.cs' searches only files whose name ends in .cs, so Readme.md is skipped
# the quotes stop the shell from expanding *.cs itself, so grep gets the pattern as written
# -l prints each file name once, however many lines match, and leaves out the text
```

- [x] B7. Count the lines in `src` that contain `TODO` or `FIXME`, any case (`-E`).

```bash
grep -rEi 'TODO|FIXME' src | wc -l
# 4

# -E turns on extended regular expressions, so | means "or"
# the quotes are needed: without them the shell reads | as a pipe
# wc -l counts the lines that grep prints, which gives one total for all files
# grep -c would print a separate count for each file instead
```

- [x] B8. Extract only the status codes (`404` and `500`) from `app.log` with `-o`, and count how often each appears.

```bash
grep -oE '\b(404|500)\b' app.log | sort | uniq -c
#  69 404
#  73 500

# -o prints only the matching text, one match per line, instead of the whole line
# \b is a word boundary: it stops 500 from matching inside 1500ms or 500ms
# the parentheses make both \b apply to 404 as well as 500
# uniq -c counts identical lines that are next to each other, so sort has to come first
```

- [x] B9. Show the first `ERROR` line with one line of context before and after it.

```bash
grep -n -m 1 -C 1 ERROR app.log
# 1:2026-12-01T10:00:04 ERROR GET /api/users/7 500 1390ms SqlException: deadlock victim
# 2-2026-12-01T10:00:34 INFO GET /api/orders/11 200 104ms

# -m 1 stops after the first matching line
# -C 1 shows one line of context on each side; -B 1 shows only the line before, -A 1 only the line after
# there is no line before it here, because the first ERROR is on line 1 of the file
# -n is optional: a colon after the number marks the match, a dash marks a context line
```

- [x] B10. Count the requests that happened in the last ten minutes of the hour (times `10:50` to `10:59`) using an anchor.

```bash
grep -c '^2026-12-01T10:5' app.log
# 101

# ^ anchors the pattern to the start of the line, so only the timestamp can match
# 10:5 is followed by any digit, so it covers every minute from 10:50 to 10:59
# -c counts the matching lines, and each line in app.log is one request
```

- [x] B11. Turn `hello world` into upper case with `tr`. Then delete all digits from `a1b2c3`, and squeeze `a   b    c` into single spaces.

```bash
echo 'hello world' | tr a-z A-Z
# HELLO WORLD

echo 'a1b2c3' | tr -d 0-9
# abc

echo 'a   b    c' | tr -s ' '
# a b c

# tr works on single characters, not words, and reads only stdin, so it needs a pipe or <
# with two sets, each character in the first is replaced by the one in the same position in the second
# -d deletes every character in the set
# -s squeezes each run of the same character into one
# the quotes matter in the last one: without them the shell drops the extra spaces before tr sees them
```

- [x] B12. Print the first and third column of `people.csv` with `cut`. Then print the log level (the second space-separated field) of the first two lines of `app.log`.

```bash
cut -d, -f1,3 people.csv
# name,city
# Anna,Berlin
# Ben,Hamburg
# Carla,Munich
# David,Berlin
# Eva,Berlin
# Felix,Hamburg
# Greta,Munich

head -n 2 app.log | cut -d' ' -f2
# ERROR
# INFO

# -d sets the delimiter (the default is a tab), -f picks the fields
# -f1,3 means fields 1 and 3; -f1-3 would mean fields 1 to 3
# the space needs quotes, otherwise the shell does not pass it to cut
# head comes first, so cut only has to process two lines
# cut keeps the original order, so -f3,1 gives the same result: use awk to swap columns
```

- [x] B13. Show the line, word and byte counts of `notes.txt` in one command.

```bash
wc notes.txt
#   7  21 116 notes.txt

# the order is always lines, words, bytes, then the file name
# -l, -w and -c print only the lines, words or bytes
# -c counts bytes, -m counts characters: they differ for text such as é or ü, which take 2 bytes in UTF-8
# wc -l counts newline characters, so a last line without a newline at the end is not counted
# wc -l < notes.txt prints only the number, because wc reads stdin and has no file name to show
```

- [x] B14. Make a mixed file with `{ head -c 64 /dev/urandom; printf '\n==== secret42\n'; head -c 64 /dev/urandom; } > mixed.bin`. Show only the human-readable strings of it with `strings`, then keep only the line with two or more `=` characters.

```bash
{ head -c 64 /dev/urandom; printf '\n==== secret42\n'; head -c 64 /dev/urandom; } > mixed.bin

strings mixed.bin
# S+Kj9
# ==== secret42
# UM!1F
# 'uU`

strings mixed.bin | grep -E '={2,}'
# ==== secret42

# { ...; } groups the commands, so > sends the output of all three to one file
# head -c 64 /dev/urandom gives 64 random bytes
# strings prints every run of 4 or more printable characters, so random bytes can show up as short noise lines
# the noise lines differ each time, only ==== secret42 is always there
# ={2,} means two or more = in a row; -E is needed for the {2,} without backslashes
# strings goes first, because grep on a binary file often prints only "binary file matches"
```

- [x] B15. From the line `==== secret42`, print only the text after the `=` characters, once with `grep -oP` and `\K`, once with `sed`.

```bash
strings mixed.bin | grep -oP '=+ \K.*'
# secret42

strings mixed.bin | sed -nE 's/^=+ //p'
# secret42

# grep: -o prints only the match, -P turns on Perl regular expressions, which \K needs
# =+ matches one or more = and then a space, \K drops that from the result, .* matches the rest of the line
# sed: s/old/new/ with an empty new part deletes the match, ^ ties it to the start of the line
# -n and p print only the lines where something was replaced, so the noise lines are dropped
```

- [x] B16. Encode the text `hello linux` with `base64` and save it in `encoded.txt`. Then decode the file again with `base64 -d`.

```bash
echo 'hello linux' | base64 > encoded.txt
cat encoded.txt
# aGVsbG8gbGludXgK

base64 -d encoded.txt
# hello linux

# base64 turns any bytes into plain text: A-Z, a-z, 0-9, + and /, with = as padding at the end
# every 3 bytes become 4 characters, so the encoded text is about a third longer
# echo adds a newline, which is encoded too: 12 bytes become 16 characters, with no = padding needed
# -d decodes, and base64 accepts a file name, so no pipe or < is needed
# base64 is an encoding, not encryption: anyone can decode it without a key
```

- [x] B17. Decode the base64 text `SGVsbG8gTGludXg=` without creating a file, using `echo` and a pipe. Why does `echo -n` matter when you encode?

```bash
echo 'SGVsbG8gTGludXg=' | base64 -d; echo
# Hello Linux

echo -n 'Hello Linux' | base64
# SGVsbG8gTGludXg=

echo 'Hello Linux' | base64
# SGVsbG8gTGludXgK

# base64 -d reads stdin when there is no file name, so a pipe is enough
# the decoded text has no newline at the end: the extra echo puts the prompt on a new line
# echo adds a newline, and base64 encodes that too, so the result is different
# echo -n leaves the newline out, so only the text itself is encoded
```

- [x] B18. With `tr`, rotate every letter of `Hello Linux` by 13 positions (ROT13), keeping the case. Then run the result through the same command again. What do you get, and why?

```bash
echo 'Hello Linux' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
# Uryyb Yvahk

echo 'Hello Linux' | tr 'A-Za-z' 'N-ZA-Mn-za-m' | tr 'A-Za-z' 'N-ZA-Mn-za-m'
# Hello Linux

# tr replaces each character in the first set with the one in the same position in the second: A becomes N, B becomes O
# N-ZA-M is the alphabet starting at N: after Z it continues with A to M
# upper and lower case have their own ranges, so the case is kept
# the space is not in the first set, so it stays as it is
# running it twice gives the original text: 13 + 13 = 26, a full turn of the alphabet
```

## Part B2: regular expressions

These drills cover Chapter 19. Use `grep` on the practice files. Start without `-E`, and add it only when the pattern needs an extended operator (`?`, `+`, `{ }`, `|`, `( )`), so you learn which ones need it.

- [x] R1. The any character: show the lines of `notes.txt` that contain `t`, then any one character, then `e`. Why does `The quick brown fox` not match?

```bash
grep 't.e' notes.txt
# the end

# . matches exactly one character, any character: here the h of the
# The quick brown fox has The, but with an upper case T, and grep is case-sensitive by default
# with -i it would match too: grep -i 't.e' notes.txt
```

- [x] R2. Run `grep -c '.' app.log` and `grep -c '\.' app.log`. Why are the counts so different?

```bash
grep -c '.' app.log
# 600

grep -c '\.' app.log
# 0

# '.' matches any character, so every line that is not empty matches: all 600
# '\.' escapes the dot, so it matches only a real dot, and the log lines contain none
# the same trap catches file names: grep 'app.log' also matches applog or app-log
# to match only a real dot, escape it: grep 'app\.log'
```

- [x] R3. Anchors: count the lines of `app.log` that end with `ms`. Which log level do they belong to, and why?

```bash
grep -c 'ms$' app.log
# 458

# $ anchors the pattern to the end of the line, so ms in the middle of a line does not count
# 458 is the number of INFO lines: they have no message, so the duration (like 104ms) is the last field
#   2026-12-01T10:00:34 INFO GET /api/orders/11 200 104ms
# WARN and ERROR lines end with their message, such as Not found or SqlException: deadlock victim
# the setup's sed 's/ $//' strips the trailing space after the empty INFO message,
# without it the INFO lines would end with "ms " and the count would be 0
```

- [x] R4. Bracket expressions: show the people in `people.csv` whose name starts with a letter from `A` to `D`.

```bash
grep '^[A-D]' people.csv
# Anna,dev,Berlin,5200
# Ben,ops,Hamburg,4800
# Carla,dev,Munich,5600
# David,qa,Berlin,4300

# [A-D] matches exactly one character in the range A to D, the same as [ABCD]
# ^ anchors it to the start of the line, so only the first letter of the name is checked
# Eva, Felix and Greta start with a letter outside the range
# the header name,team,... starts with a lower case n, so it does not match
# without ^ any line with A to D anywhere would match, such as Eva,ops,Berlin,5000 (the B of Berlin)
```

- [x] R5. Negation: show the lines of `notes.txt` that do **not** start with an upper case letter, using a bracket expression. How is this different from `grep -v '^[A-Z]'`?

```bash
grep '^[^A-Z]' notes.txt
# linux is everywhere
# todo: learn sed
# the end

# a ^ right after [ negates the set: [^A-Z] is one character that is not A to Z
# the first ^ (outside the brackets) is still the start-of-line anchor
# [^A-Z] needs a character to be there, so an empty line does not match
# grep -v '^[A-Z]' prints every line that does not match, empty lines included
# notes.txt has no empty lines, so both give the same result here, but this shows the difference:

printf 'abc\n\nXyz\n' | grep '^[^A-Z]'
# abc

printf 'abc\n\nXyz\n' | grep -v '^[A-Z]'
# abc
# (an empty line)
```

- [x] R6. POSIX character classes: repeat R4's idea with `[[:upper:]]` to show the lines of `notes.txt` that start with an upper case letter. Then show the lines that contain punctuation, and count the lines of `people.csv` that contain a digit.

```bash
grep '^[[:upper:]]' notes.txt
# Linux is fun
# TODO: learn awk
# Pipes connect commands
# The quick brown fox

grep '[[:punct:]]' notes.txt
# TODO: learn awk
# todo: learn sed

grep -c '[[:digit:]]' people.csv
# 7

# [[:upper:]] matches one upper case letter; ^ anchors it to the start of the line, like R4's ^[A-D]
# [[:punct:]] matches one punctuation character: only the two todo lines have one, the colon
# [[:digit:]] matches one digit: every line but the header has a salary, so 7 lines match
# a class goes inside a bracket expression, so you write two pairs of brackets: [[:upper:]]
# others: [:lower:] [:alpha:] [:digit:] [:alnum:] [:space:] [:punct:]
# a range like [A-Z] depends on the locale; in some locales it also matches lower case letters
# [[:upper:]] always means upper case letters, so prefer the classes in scripts
```

- [x] R7. The `?` quantifier: search `src` recursively for `TODO` followed by an optional colon and then a space, with one pattern.

```bash
grep -rE 'TODO:? ' src
# src/App/Program.cs:// TODO: add logging
# src/Lib/Util.cs:// TODO fix
# src/Lib/Readme.md:TODO docs

# ? makes the element before it optional: zero or one time
# so TODO:? matches both TODO (Util.cs, Readme.md) and TODO: (Program.cs)
# -r searches src recursively and puts the file name in front of each match
# the order of the files can differ: grep -r lists them in the order the file system returns them
# ? is an extended regex operator, hence -E; without -E grep treats ? as a literal question mark
# in basic mode escape it instead (a GNU extension):
grep -r 'TODO:\? ' src
```

- [x] R8. The `*` quantifier: run `printf 'ac\nabc\nabbbc\nadc\n' | grep 'ab*c'`. Which lines match, and why `ac`? Then count the `ERROR` lines for `/api/users` with `.*`.

```bash
printf 'ac\nabc\nabbbc\nadc\n' | grep 'ab*c'
# ac
# abc
# abbbc

# * means zero or more of the element before it, so b* also matches no b at all: ac matches
# ab*c is not "an a, some b's, then a c" but: an a, then zero or more b's, then a c
#   ac    -> a, zero b's, c    -> printed
#   abc   -> a, one b, c       -> printed
#   abbbc -> a, three b's, c   -> printed
#   adc   -> a, zero b's, then d instead of c -> not printed
# * applies only to the one element right before it, here the b
# it is not a shell wildcard: in a regex "anything" is .*, not *

# to require at least one b, use + (one or more); it is an extended operator, so it needs -E
printf 'ac\nabc\nabbbc\nadc\n' | grep -E 'ab+c'
# abc
# abbbc

# in basic mode write the same as abb*c: one b, then zero or more

grep -c 'ERROR.*/api/users' app.log
# 16

# .* is any character, any number of times: anything, or nothing, between ERROR and /api/users
#   2026-12-01T10:00:04 ERROR GET /api/users/7 500 1390ms SqlException: deadlock victim
#   here .* covers " GET "
# * also works in basic mode, without -E (unlike ? in R7)
```

- [x] R9. The `{ }` quantifier: count the requests in `app.log` that took 1000 ms or more, by matching a four-digit duration.

```bash
grep -cE ' [0-9]{4}ms' app.log
# 28

# {4} means exactly 4 times, so [0-9]{4} is four digits in a row: 1000 to 9999
# ms after it makes sure the number is a duration, not the status code or a timestamp
# the space in front makes sure the number starts there; without it, a five-digit 12345ms would match too
# only ERROR requests take that long: INFO and WARN get 5 to 204 ms, ERROR 100 to 1599 ms
#   2026-12-01T10:00:04 ERROR GET /api/users/7 500 1390ms SqlException: deadlock victim
# {n} is exactly n times, {n,} n or more, {n,m} n to m times
# so ' [0-9]{4,}ms' would be safer for a log with durations of 10000 ms or more
# { } is an extended operator, hence -E; without -E write the braces with a backslash: ' [0-9]\{4\}ms'
```

- [x] R10. Alternation and groups: count the requests in `app.log` to `/api/items` or `/api/orders` that have a numeric ID, with one pattern.

```bash
grep -cE '/api/(items|orders)/[0-9]+ ' app.log
# 237

# /api/            the literal text /api/
# (items|orders)   items or orders
# /                a literal slash
# [0-9]+           one or more digits: the numeric ID
# a space          the end of the path, so the ID is all digits
#   2026-12-01T10:00:34 INFO GET /api/orders/11 200 104ms

# | has the lowest priority: without a group it splits the whole pattern in two halves
# ( ) keeps the choice between items and orders only
# without the group, '/api/items|orders/[0-9]+ ' means /api/items OR orders/[0-9]+
# that gives the same count here, because every /api/items request has a numeric ID,
# but on another log it would also count /api/items without an ID, like /api/items/abc
# ( ), | and + are extended operators, hence -E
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
