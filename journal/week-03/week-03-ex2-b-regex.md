[← Exercise 2: Text tools](week-03-ex2-text-tools.md)

# Week 3 notes - Exercise 2b: regular expressions

> Master grep (with -r, -i, -E), sed, awk, sort, uniq, cut, tr, xargs, wc.

Exercises: [Part B2: regular expressions](../../weeks/week-03/week-03-exercises.md#part-b2-regular-expressions).

Run from `~/tmp/pipes-lab`. Check against the [solutions](../../weeks/week-03/week-03-solutions.md) afterwards.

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
