[← Week 3 - Pipes and text tools](week-03-pipes-and-text-tools.md) | [Exercises](week-03-exercises.md) | [Plan](week-03-plan.md) | [Author's journal](../../journal/week-03/week-03-journal.md)

# Week 03 - Solutions

Peek only after you tried the [exercises](week-03-exercises.md). Run everything from `~/tmp/pipes-lab`, built by the setup in the exercises file.

## Part A: redirection and pipes

- **A1.** Write the output of `date` to `out.txt`, then append the output of `hostname`. Show the file.

```bash
date > out.txt
hostname >> out.txt
cat out.txt
```

- **A2.** Run `ls /nonexistent` and send only the error message to `err.txt`. Check that nothing appeared on the screen.

```bash
ls /nonexistent 2> err.txt
cat err.txt
```

- **A3.** Run `ls /nonexistent /tmp` so that stdout goes to `out.txt` and stderr goes to `err.txt`, in one command. What is in each file?

```bash
ls /nonexistent /tmp > out.txt 2>  err.txt
cat out.txt
cat err.txt
```

- **A4.** Send both streams of the same command to one file, once with `2>&1` and once with `&>`.

```bash
ls /nonexistent /tmp > combined.txt 2>&1
cat combined.txt
ls /nonexistent /tmp &> combined.txt
cat combined.txt
```

- **A5.** Count the `.conf` files under `/etc` without the permission-denied noise.

```bash
find /etc -type f -name '*.conf' 2>/dev/null | wc -l

# explanation:
# 1. find /etc -name '*.conf' searches /etc recursively for names ending
# in .conf. If you only want regular files, and not directories or symlinks that happen to end in .conf, add -type f:
# 2. 2>/dev/null sends stderr to /dev/null. The "Permission denied" messages go to stderr, so this removes them and leaves stdout alone.
# 3. | wc -l counts the lines on stdout, which is one per match.
```

- **A6.** Run `ls /usr/bin | tee bins.txt | wc -l`. How many lines went into `bins.txt`? Then use `tee -a` to add a line to it.

```bash
# Count the number of lines in /usr/bin and save the output to bins.txt
ls /usr/bin | tee bins.txt | wc -l # 1037
wc -l bins.txt # 1037

# Append a line to bins.txt using tee -a
echo "my extra line" | tee -a bins.txt
wc -l bins.txt # 1038
```

NOTE: what is the difference between `tee` and `>`?
The `>` operator is used for output redirection in the shell. It takes the output of a command and writes it to a file, overwriting the file if it already exists. For example, `ls > file.txt` will write the output of the `ls` command to `file.txt`, replacing any existing content in that file.

The `tee` command, on the other hand, is used to read from standard input and write to both standard output and one or more files simultaneously. It allows you to see the output of a command on the terminal while also saving it to a file. For example, `ls | tee file.txt` will display the output of `ls` on the terminal and also write it to `file.txt`. If you use `tee -a file.txt`, it will append the output to the file instead of overwriting it.

- **A7.** Count the words in the text `one two three` with a here-string.

```bash
wc -w <<< "one two three" # 3
```

- **A8.** Compare `wc -l app.log` with `wc -l < app.log`. What differs, and why?

```bash
# Explain the difference between `wc -l app.log` and `wc -l < app.log`

wc -l app.log
# wc gets the filename as an argument. It opens the file itself, so it knows the name and prints it after the count.

wc -l < app.log
# The shell opens app.log and connects it to wc's standard input before wc starts.
# wc never sees a filename. It just reads an anonymous stream, so it prints only the number.
```

- **A9.** Copy `notes.txt` to `n2.txt`, then run `sort n2.txt > n2.txt`. What is in `n2.txt` afterwards, and why? How do you sort a file in place safely?

```bash
#n2.txt is empty after the sort. why?

# When you run sort n2.txt > n2.txt, this happens in order:
# 1. the shell sees > n2.txt and opens the file for writing, and empties the file to 0 bytes right away
# 2. only then the shell start sort n2.txt
# 3. sort opens n2.txt but file already empty ...
# 4. sorts writes its sorted output ... nothing ... into n2.txt

# SOLUTION:
sort -o n2.txt n2.txt

```

## Part B: `grep`, `tr`, `cut`, `wc`

- **B1.** Show the lines of `notes.txt` that contain `linux`, ignoring case.

```bash
grep -i linux notes.txt
```

- **B2.** Show the matching lines of `todo` (any case) with their line numbers.

```bash
grep -in todo notes.txt
```

- **B3.** Count the lines of `notes.txt` that do **not** contain `todo` (any case).

```bash
grep -vic todo notes.txt
# or
grep -vi todo notes.txt | wc -l
```

- **B4.** Find the whole word `the` in `notes.txt`. Which line matches, and why not `The`?

```bash
grep -nw the notes.txt
```

- **B5.** Search `src` recursively for `TODO` and show file name and line number.

```bash
grep -rn TODO src
```

- **B6.** Repeat B5 for `.cs` files only, then list only the names of the files that contain `TODO`.

```bash
# --include limits the search to .cs files
grep -rn --include='*.cs' TODO src
```

- **B7.** Count the lines in `src` that contain `TODO` or `FIXME`, any case (`-E`).

```bash
# -E turns on extended regular expressions, so | means "or". wc -l counts the lines
# Keep the quotes around the pattern. Without them, the shell reads | as a pipe.
grep -rEi 'TODO|FIXME' src | wc -l
```

- **B8.** Extract only the status codes (`404` and `500`) from `app.log` with `-o`, and count how often each appears.

```bash
grep -oE '\b(404|500)\b' app.log | sort | uniq -c
# -o prints only the matched text instead of the whole line. sort | uniq -c then counts each code:
# - \b is a word boundary. It stops grep from matching 404 inside a longer number such as 14042.
# - uniq -c only counts lines that are next to each other, so sort has to run first.
```

- **B9.** Show the first `ERROR` line with one line of context before and after it.

```bash
grep -m 1 -C 1 ERROR app.log

#- -B 1 shows only the line before, and -A 1 only the line after. -C 1 does both.
# - GNU grep still prints the line after the match, even though -m 1 stops the search there.
```

- **B10.** Count the requests that happened in the last ten minutes of the hour (times `10:50` to `10:59`) using an anchor.

```bash
grep -c '^2026-12-01T10:5' app.log
# Every line in app.log starts with a timestamp like 2026-12-01T10:53:17. ^ anchors the pattern to the start of the line, and -c counts the matches:
# 10:5 covers every minute from 10:50 to 10:59. Because of the ^, grep only matches it inside the timestamp, not somewhere later in the line.
```

- **B11.** Turn `hello world` into upper case with `tr`. Then delete all digits from `a1b2c3`, and squeeze `a   b    c` into single spaces.

```bash
echo "hello world" | tr a-z A-Z    # HELLO WORLD
# - echo prints "hello world" to stdout, and the pipe | sends it to the stdin of tr.
# - tr (translate) reads stdin, replaces characters one by one and writes the result to stdout. It never takes a filename, so it is fed through a pipe or <.
# - a-z is SET1 (the characters to find), A-Z is SET2 (their replacements). Each character maps to the one in the same position: a→A, b→B, … z→Z.
# - Characters that are not in SET1 (the space, the newline) pass through unchanged.
# - Locale-safe alternative: tr '[:lower:]' '[:upper:]' (quote it, so the shell does not treat the brackets as a glob).
# - Bash only, without starting a new process: s="hello world"; echo "${s^^}"

echo "a1b2c3" | tr -d 0-9          # abc: -d deletes every character in the set
echo "a   b    c" | tr -s ' '      # a b c: -s squeezes repeated spaces into one
```

- **B12.** Print the first and third column of `people.csv` with `cut`. Then print the log level (the second space-separated field) of the first two lines of `app.log`.

```bash
cut -d, -f1,3 people.csv
cut -d' ' -f2 app.log | head -2
```

- **B13.** Show the line, word and byte counts of `notes.txt` in one command.

```bash
wc notes.txt
# B13: lines, words, bytes (7 21 116)
# wc counts newline characters, so a last line without a trailing newline is not counted
# wc -l, -w, -c show only lines, words or bytes; wc -l < notes.txt prints the number without the file name
```

- **B14.** Make a mixed file with `{ head -c 64 /dev/urandom; printf '\n==== secret42\n'; head -c 64 /dev/urandom; } > mixed.bin`. Show only the human-readable strings of it with `strings`, then keep only the line with two or more `=` characters.

```bash
{ head -c 64 /dev/urandom; printf '\n==== secret42\n'; head -c 64 /dev/urandom; } > mixed.bin

strings mixed.bin | grep -E '={2,}'

# B14: strings drops the binary noise, grep keeps the line with ==
# { ...; } groups the commands so > sends all their output to one file: random bytes, a readable line, random bytes

# strings prints every run of 4 or more printable characters, so random bytes can add short noise lines
# grep -E '={2,}' keeps only lines with 2 or more = in a row; without -E write '=\{2,\}'
# plain grep on a binary file only prints "Binary file matches", which is why strings goes first
```

- **B15.** From the line `==== secret42`, print only the text after the `=` characters, once with `grep -oP` and `\K`, once with `sed`.

```bash
strings mixed.bin | grep -oP '={2,}\s*\K\S+'
# B15: \K discards everything matched so far, so only secret42 is printed
# grep -o prints only the matched part of the line, -P turns on Perl regex (needed for \K)
# ={2,} matches 2 or more =, \s* any spaces, \K "forget what matched so far", \S+ the non-space text after it
strings mixed.bin | sed -nE 's/^=+ *//p'
# B15: sed strips the leading = and spaces instead
# s/^=+ *// replaces one or more = at the start (^=+) plus any spaces ( *) with nothing
# -n stops sed printing every line, the p flag prints only lines where the substitution happened, so the noise lines are dropped
```

- **B16.** Encode the text `hello linux` with `base64` and save it in `encoded.txt`. Then decode the file again with `base64 -d`.

```bash
echo 'hello linux' | base64 > encoded.txt
# B16: aGVsbG8gbGludXgK
base64 -d encoded.txt
# B16: hello linux

# base64 turns any bytes into text made of A-Z, a-z, 0-9, + and /, with = as padding; every 3 bytes become 4 characters
# echo adds a newline, so 12 bytes (hello linux + \n) are encoded; the final K is that newline
# base64 is an encoding, not encryption: anyone can decode it with base64 -d, no key needed
```

- **B17.** Decode the base64 text `SGVsbG8gTGludXg=` without creating a file, using `echo` and a pipe. Why does `echo -n` matter when you encode?

```bash
echo 'SGVsbG8gTGludXg=' | base64 -d; echo                  # B17: Hello Linux
echo -n 'hello linux' | base64                             # B17: aGVsbG8gbGludXg= (without -n: aGVsbG8gbGludXgK)
# echo sends the encoded text through the pipe, base64 -d decodes it, so no file is needed
# the encoded text holds no newline, so the output has none either; the extra echo ends the line so the prompt starts on a new one
# ; runs the next command after the first one finishes, whether it succeeded or not
# without -n, echo adds a newline that gets encoded too, so the result (and the decoded secret) differs
```

- **B18.** With `tr`, rotate every letter of `Hello Linux` by 13 positions (ROT13), keeping the case. Then run the result through the same command again. What do you get, and why?

```bash
echo 'Hello Linux' | tr 'A-Za-z' 'N-ZA-Mn-za-m'            # B18: Uryyb Yvahk
echo 'Uryyb Yvahk' | tr 'A-Za-z' 'N-ZA-Mn-za-m'            # B18: Hello Linux
# tr swaps each character of the first set for the character at the same position in the second set
# N-ZA-Mn-za-m is the alphabet starting at N, so A becomes N, M becomes Z and N wraps around to A
# upper case maps to upper case and lower case to lower case, so the case is kept; the space is in neither set and stays
# the alphabet has 26 letters, so rotating by 13 twice is a full turn: ROT13 is its own inverse, the same command encodes and decodes
```

## Part B2: regular expressions

- **R1.** The any character: show the lines of `notes.txt` that contain `t`, then any one character, then `e`. Why does `The quick brown fox` not match?

```bash
grep 't.e' notes.txt                                       # R1: the end
# . matches exactly one character, any character: here the h of the
# The quick brown fox has the, but with an upper case T, and grep is case sensitive without -i
```

- **R2.** Run `grep -c '.' app.log` and `grep -c '\.' app.log`. Why are the counts so different?

```bash
grep -c '.' app.log                                        # R2: 600
grep -c '\.' app.log                                       # R2: 0
# '.' matches any character, so every line that is not empty matches: all 600
# '\.' escapes the dot, so it matches only a real dot, and the log lines contain none
# the same trap catches file names: grep 'app.log' also matches applog or app-log
```

- **R3.** Anchors: count the lines of `app.log` that end with `ms`. Which log level do they belong to, and why?

```bash
grep -c 'ms$' app.log                                      # R3: 458
# $ anchors the pattern to the end of the line
# 458 is the number of INFO lines: they have no message, so the duration (like 104ms) is the last field
# WARN and ERROR lines end with their message, such as Not found
```

- **R4.** Bracket expressions: show the people in `people.csv` whose name starts with a letter from `A` to `D`.

```bash
grep '^[A-D]' people.csv                                   # R4: Anna, Ben, Carla, David
# [A-D] matches one character in the range A to D; ^ anchors it to the start of the line
# the header name,team,... starts with a lower case n, so it does not match
```

- **R5.** Negation: show the lines of `notes.txt` that do **not** start with an upper case letter, using a bracket expression. How is this different from `grep -v '^[A-Z]'`?

```bash
grep '^[^A-Z]' notes.txt                                   # R5: linux is everywhere, todo: learn sed, the end
# a ^ right after [ negates the set: [^A-Z] is one character that is not A to Z
# the first ^ (outside the brackets) is still the start-of-line anchor
# [^A-Z] needs a character to be there, so an empty line does not match;
# grep -v '^[A-Z]' prints every line that does not match, empty lines included
```

- **R6.** POSIX character classes: repeat R4's idea with `[[:upper:]]` to show the lines of `notes.txt` that start with an upper case letter. Then show the lines that contain punctuation, and count the lines of `people.csv` that contain a digit.

```bash
grep '^[[:upper:]]' notes.txt                              # R6: Linux is fun, TODO: learn awk, Pipes connect commands, The quick brown fox
grep '[[:punct:]]' notes.txt                               # R6: the two lines with a colon
grep -c '[[:digit:]]' people.csv                           # R6: 7, every line but the header
# a class goes inside a bracket expression, so you write two pairs of brackets: [[:upper:]]
# others: [:lower:] [:alpha:] [:digit:] [:alnum:] [:space:] [:punct:]
# a range like [A-Z] depends on the locale; in some locales it also matches lower case letters
# [[:upper:]] always means upper case letters, so prefer the classes in scripts
```

- **R7.** The `?` quantifier: search `src` recursively for `TODO` followed by an optional colon and then a space, with one pattern.

```bash
grep -rE 'TODO:? ' src                                     # R7: all three TODO lines
# ? makes the element before it optional: zero or one time
# so TODO:? matches both TODO (Util.cs, Readme.md) and TODO: (Program.cs)
# ? is an extended regex operator, hence -E; in basic mode write 'TODO:\? '
```

- **R8.** The `*` quantifier: run `printf 'ac\nabc\nabbbc\nadc\n' | grep 'ab*c'`. Which lines match, and why `ac`? Then count the `ERROR` lines for `/api/users` with `.*`.

```bash
printf 'ac\nabc\nabbbc\nadc\n' | grep 'ab*c'               # R8: ac, abc, abbbc
grep -c 'ERROR.*/api/users' app.log                        # R8: 16
# * means zero or more of the element before it, so b* also matches no b at all: ac matches
# adc does not: d is not a b
# .* is any character, any number of times: anything, or nothing, between ERROR and /api/users
# * also works in basic mode, without -E
```

- **R9.** The `{ }` quantifier: count the requests in `app.log` that took 1000 ms or more, by matching a four-digit duration.

```bash
grep -cE ' [0-9]{4}ms' app.log                             # R9: 28
# {4} means exactly 4 times, so [0-9]{4} is four digits in a row
# the space in front makes sure the number starts there; without it, a five-digit 12345ms would match too
# {n,m} is n to m times, {n,} n or more, so ' [0-9]{4,}ms' would be safer for longer durations
```

- **R10.** Basic vs. extended: write R9 again without `-E`. Then compare `printf 'a|b\nab\na\n' | grep 'a|b'` with the same command using `grep -E`.

```bash
grep -c ' [0-9]\{4\}ms' app.log                            # R10: 28, the same as R9
printf 'a|b\nab\na\n' | grep 'a|b'                        # R10: a|b
printf 'a|b\nab\na\n' | grep -E 'a|b'                     # R10: a|b, ab, a
# in basic mode (BRE) { } ? + | ( ) are plain characters; a backslash turns them into operators
# in extended mode (-E, ERE) it is the other way round, which is easier to read
# without -E, 'a|b' looks for the three characters a|b literally, so only the first line matches
# with -E, | means or, so every line with an a or a b matches
```

- **R11.** Alternation and groups: count the requests in `app.log` to `/api/items` or `/api/orders` that have a numeric ID, with one pattern.

```bash
grep -cE '/api/(items|orders)/[0-9]+ ' app.log             # R11: 237
# ( ) groups the alternation, so | chooses only between items and orders
# without the group, '/api/items|orders/[0-9]+ ' means /api/items OR orders/[0-9]+
# [0-9]+ is one or more digits, and the space after it ends the path
```

- **R12.** Putting it together: from `printf '555-1234\n5551234\n555-12345\n(555) 123-4567\n12-3456\n'`, keep only the lines that are exactly three digits, a dash and four digits.

```bash
printf '555-1234\n5551234\n555-12345\n(555) 123-4567\n12-3456\n' | grep -E '^[0-9]{3}-[0-9]{4}$'   # R12: 555-1234
# ^ and $ together make the pattern match the whole line, not just a part of it
# without the anchors, 555-12345 would match (it contains 555-1234) and so would (555) 123-4567
# this is the usual way to validate a format: anchor both ends and describe every character
```

## Part C: `sort` and `uniq`

- **C1.** Sort `notes.txt` alphabetically. Which lines come first, and where do the lines starting with a lower case letter go?

```bash
sort notes.txt
# C1: Linux is fun, Pipes connect commands, TODO: learn awk, The quick brown fox, linux is everywhere, the end, todo: learn sed
# with the C.UTF-8 locale sort compares character codes: A-Z (65-90) come before a-z (97-122)
# so the upper case lines come first and the lower case lines go to the end as their own sorted group
# TODO comes before The because O (79) is lower than h (104)
# in a locale like en_US.UTF-8 upper and lower case are mixed, so Linux and linux end up next to each other
LC_ALL=C sort notes.txt                                    # always byte order, whatever the locale
sort -f notes.txt                                          # -f ignores case, so upper and lower case are mixed
```

- **C2.** Sort the numbers `10`, `9` and `100` with a plain `sort`, then with `sort -n`. Why do they differ?

```bash
printf '10\n9\n100\n' | sort                               # C2: 10, 100, 9 (text order)
printf '10\n9\n100\n' | sort -n                            # C2: 9, 10, 100 (numeric)
# plain sort compares the lines as text, character by character, like words in a dictionary
# 10 and 100 start with 1, which comes before 9, so both go first; 10 is a prefix of 100, so the shorter one comes first
# sort -n reads the number at the start of each line and compares the values: 9 < 10 < 100
# use -n whenever a column holds numbers, otherwise 100 ends up before 9
```

- **C3.** Skip the header of `people.csv` and show the best-paid person by sorting on the fourth field.

```bash
tail -n +2 people.csv | sort -t, -k4 -n | tail -1          # C3: Felix,dev,Hamburg,5900
tail -n +2 people.csv | sort -t, -k4 -nr | head -1         # C3: same result, sorted high to low
# tail -n +2 prints from line 2 onwards, so the header name,team,city,salary is skipped
# -t, uses the comma as field separator, -k4 sorts on the fourth field (salary), -n compares the values as numbers
# all salaries have 4 digits, so text order would work here too, but -n stays correct once a salary like 10000 shows up
# tail -1 keeps the last line, the highest salary; with -r (reverse) it is the first line, so head -1
# -k4 means from field 4 to the end of the line; salary is the last field, so -k4,4 (field 4 only) gives the same here
```

- **C4.** From the lines `a`, `b`, `a` (use `printf`), show unique lines with `sort -u`, then count them with `sort | uniq -c`, and show only the duplicated one with `uniq -d`.

```bash
printf 'a\nb\na\n' | sort -u                               # C4: a, b
printf 'a\nb\na\n' | sort | uniq -c                        # C4: 2 a, 1 b
printf 'a\nb\na\n' | sort | uniq -d                        # C4: a
# printf turns each \n into a newline, so the input is three lines: a, b, a
# sort -u sorts and keeps one copy of each line, the same as sort | uniq in one command
# uniq -c puts in front of each line how often it occurs, uniq -d shows only the lines that occur more than once
# uniq only compares a line with the one right before it, so sort first puts equal lines next to each other
```

- **C5.** Run `uniq` on the same input without sorting first. What changes?

```bash
printf 'a\nb\na\n' | uniq                                  # C5: a, b, a (nothing is removed)
printf 'a\nb\na\n' | uniq -c                               # C5: 1 a, 1 b, 1 a (each a is counted separately)
printf 'a\na\nb\n' | uniq                                  # C5: a, b (equal lines that are neighbours are collapsed)
# uniq only compares a line with the one right before it; the two a are separated by b, so it never sees them side by side
# that is why the usual pattern is sort | uniq: sort puts equal lines next to each other, then uniq can remove or count them
```

- **C6.** Count how many log lines there are per level (`INFO`, `WARN`, `ERROR`), most frequent first.

```bash
cut -d' ' -f2 app.log | sort | uniq -c | sort -rn          # C6: 458 INFO, 73 ERROR, 69 WARN
# the level is the second field of each line when you split on spaces
# cut -d' ' -f2 keeps only that field, sort puts equal levels next to each other so uniq -c can count them
# sort -rn sorts the counts as numbers (-n), highest first (-r)
# sort | uniq -c | sort -rn is the usual pattern for "count each value, most frequent first"
awk '{print $2}' app.log | sort | uniq -c | sort -rn       # same result; awk also copes with several spaces in a row, cut does not
```

- **C7.** Sort the sizes `1K`, `1G` and `1M` from largest to smallest with `sort -h`.

```bash
printf '1K\n1G\n1M\n' | sort -hr                           # C7: 1G, 1M, 1K
# -h (human-numeric) understands the size suffixes K < M < G < T, as printed by du -h, ls -lh and df -h
# -r reverses the order, so the largest comes first
printf '1K\n1G\n1M\n' | sort -r                            # 1M, 1K, 1G: text order, the letters G < K < M decide
printf '1K\n1G\n1M\n' | sort -nr                           # 1M, 1K, 1G: -n only reads the 1, all equal, so text order decides again
du -h ~ 2>/dev/null | sort -hr | head -5                   # typical use: the biggest folders in your home (the first line is the home folder itself)
```

- **C8.** From the lines `a`, `b`, `a`, `c` (use `printf`), show only the lines that occur exactly once. Why is the `sort` needed before `uniq -u`?

```bash
printf 'a\nb\na\nc\n' | sort | uniq -u                     # C8: b, c
printf 'a\nb\na\nc\n' | uniq -u                            # a, b, a, c: without sort the two a are not neighbours, so each counts as unique
# uniq -u keeps only the lines that occur once, the opposite of uniq -d
# uniq only compares a line with the one right before it, so sort must first put the two a next to each other
```

## Part D: `sed`

- **D1.** Replace `linux` with `Linux` in the second line of `notes.txt` and print the result (do not change the file).

```bash
sed -n '2s/linux/Linux/p' notes.txt                        # D1: Linux is everywhere
sed '2s/linux/Linux/' notes.txt                            # D1: the whole file, with only line 2 changed
# s/linux/Linux/ replaces the first linux on a line with Linux; the 2 in front is an address, so only line 2 is changed
# -n stops sed printing every line, the p flag prints the line only when the substitution happened
# without -i sed never touches the file, it only writes the result to the screen
```

- **D2.** Replace every `o` with `0` in the first line (the `g` flag).

```bash
sed -n '1s/o/0/gp' notes.txt                               # D2: no output: line 1 (Linux is fun) has no o, so nothing is replaced
sed -n '6s/o/0/p' notes.txt                                # D2: The quick br0wn fox (line 6 has two o; without g only the first changes)
sed -n '6s/o/0/gp' notes.txt                               # D2: The quick br0wn f0x (with g every o on the line changes)
# s/o/0/ replaces only the first match on each line, 
# the g flag (global) replaces every match on the line
# the number in front is the address, the line the command works on; 
# -n with p prints only lines where a substitution happened
```

- **D3.** Print only lines 2 to 4 of `notes.txt`.

```bash
sed -n '2,4p' notes.txt                                    # D3: linux is everywhere, TODO: learn awk, todo: learn sed
# 2,4 is an address range: from line 2 up to and including line 4
# p prints the lines in the range;
# -n stops the automatic printing, otherwise every line is printed and lines 2-4 twice
```

- **D4.** Show `notes.txt` without the lines that contain `TODO`. Is `todo` removed too?

```bash
sed '/TODO/d' notes.txt                                    # D4: every line except TODO: learn awk
# /TODO/ is a pattern address: the command runs only on lines that contain TODO
# d deletes those lines from the output, the other lines are printed as usual
# todo: learn sed stays: sed patterns are case sensitive
# the I flag makes the pattern case insensitive (GNU sed): sed '/TODO/Id' removes both
```

- **D5.** Copy `notes.txt` to `n3.txt`. Replace `fun` with `great` **in place**, keeping a backup, and use `diff` to see the change.

```bash
cp notes.txt n3.txt
sed -i.bak 's/fun/great/' n3.txt
diff n3.txt.bak n3.txt                                     # D5: 1c1, < Linux is fun, ---, > Linux is great
# -i (in place) writes the result back into the file instead of to the screen
# .bak right after -i first saves the original as n3.txt.bak; no space between -i and .bak
# diff old new shows what changed: 1c1 means line 1 was changed into line 1, < is old and > is new
# diff exits with 1 when the files differ and 0 when they are the same, so $? is 1 here: not an error
```

- **D6.** In `app.log`, put a space between each duration number and `ms` (`187ms` becomes `187 ms`) using `-E` and a back-reference. Show the first line.

```bash
sed -E 's/([0-9]+)ms/\1 ms/' app.log | head -1             # D6: 2026-12-01T10:00:04 ERROR GET /api/users/7 500 1390 ms SqlException: deadlock victim
# -E turns on extended regular expressions, so ( ) and + work without backslashes
# [0-9]+ matches one or more digits, ( ) makes it a group that sed remembers
# \1 is a back-reference: it puts back what group 1 matched, so 1390ms becomes 1390 ms
# without -E you need backslashes: sed 's/\([0-9]\+\)ms/\1 ms/'
```

- **D7.** Normalise the endpoints so `/api/items/7` and `/api/items/12` both become `/api/items/ID` (also for `orders` and `users`), then count the requests per endpoint.

```bash
sed -E 's#/(items|orders|users)/[0-9]+#/\1/ID#' app.log | cut -d' ' -f4 | sort | uniq -c | sort -rn
# D7: 143 /api/items/ID, 132 /weatherforecast, 120 /health, 111 /api/users/ID, 94 /api/orders/ID
# # is the delimiter instead of /, so the slashes in the paths need no escaping
# (items|orders|users) is group 1 and \1 puts it back, [0-9]+ (the id) becomes ID
```

- **D8.** Print only the `ERROR` lines of the log with `sed -n`.

```bash
sed -n '/ERROR/p' app.log                                  # D8: the 73 ERROR lines
# -n stops the automatic printing, /ERROR/p prints only the lines that match: the same as grep ERROR app.log
```

## Part E: `awk`

- **E1.** Count the log lines per level with `awk` and `uniq -c`.

```bash
awk '{print $2}' app.log | sort | uniq -c                  # E1: 73 ERROR, 458 INFO, 69 WARN
# awk splits each line on whitespace into $1, $2, ...; $2 is the level
```

- **E2.** Print the name and salary of the first two people in `people.csv`, without the header.

```bash
awk -F, 'NR>1 {print $1, $4}' people.csv | head -2         # E2: Anna 5200, Ben 4800
# -F, splits on commas, NR is the line number, so NR>1 skips the header
# the comma in print $1, $4 puts a space between the fields
```

- **E3.** Add up the salaries and print the total and the average.

```bash
awk -F, 'NR>1 {sum+=$4} END {print sum, sum/(NR-1)}' people.csv   # E3: 35300 5042.86
# sum+=$4 adds each salary, END runs after the last line
# NR is then 8, the header included, so there are NR-1 = 7 people
```

- **E4.** Count the people per team with an associative array.

```bash
awk -F, 'NR>1 {c[$2]++} END {for (t in c) print t, c[t]}' people.csv | sort   # E4: dev 3, ops 2, qa 2
# c[$2]++ uses the team as key in an associative array and counts one up per line
# for (t in c) loops over the keys in no fixed order, hence the sort
```

- **E5.** Sum the salaries per team.

```bash
awk -F, 'NR>1 {s[$2]+=$4} END {for (t in s) print t, s[t]}' people.csv | sort   # E5: dev 16700, ops 9800, qa 8800
# the same as E4, but adds the salary per team instead of counting 1
```

- **E6.** Print the log lines with a duration over 1500 ms. Why does `$6+0 > 1500` work although `$6` looks like `1585ms`?

```bash
awk '$6+0 > 1500' app.log                                  # E6: 4 lines, the slowest is 1574ms
# a condition without { action } prints the matching lines
# +0 turns $6 into a number: awk reads the leading digits of 1585ms and ignores the rest
```

- **E7.** Count the `ERROR` lines that took longer than 1000 ms.

```bash
awk '$2=="ERROR" && $6+0 > 1000 {n++} END {print n}' app.log   # E7: 27
# && combines both conditions, n++ counts the matching lines, END prints the counter
```

- **E8.** Print `start` before and `<N> lines` after the input, using `BEGIN` and `END`. What is `NR` in the `END` block?

```bash
awk 'BEGIN {print "start"} END {print NR " lines"}' app.log    # E8: start, 600 lines
# BEGIN runs before the first line is read, END after the last one
# in END, NR still holds the number of the last line read, so it is the line count
```

- **E9.** Show how many log lines have each number of fields (`NF`). Why do they differ?

```bash
awk '{print NF}' app.log | sort -n | uniq -c               # E9: 458 with 6, 69 with 8, 37 with 9, 36 with 10
# NF is the number of fields on a line
# INFO lines have no message (6 fields), WARN adds Not found (2 words), ERROR adds 3 or 4 words
```

## Part F: `xargs`

- **F1.** Count the lines of all `.cs` files under `src` with `find | xargs wc -l`.

```bash
find src -name '*.cs' | xargs wc -l                        # F1: 3 Util.cs, 2 Program.cs, 5 total
# xargs turns the lines it reads into arguments, so this runs wc -l src/Lib/Util.cs src/App/Program.cs
```

- **F2.** Print the words `a b c` one per line with `xargs -n 1`.

```bash
echo a b c | xargs -n 1                                    # F2: a, b, c on separate lines
# -n 1 passes one argument per command, so echo runs three times
```

- **F3.** Run `echo file:{}` for every `.cs` file with `xargs -I{}`.

```bash
find src -name '*.cs' | xargs -I{} echo file:{}            # F3: file:src/Lib/Util.cs, file:src/App/Program.cs
# -I{} runs the command once per input line and puts the line where {} is
```

- **F4.** Create a file named `my file.txt`. Show that `find . -name 'my*' | xargs ls` fails, then fix it with `-print0` and `-0`. Remove the file again.

```bash
touch 'my file.txt'
find . -name 'my*' | xargs ls                              # F4: fails: ls cannot access ./my and file.txt
find . -name 'my*' -print0 | xargs -0 ls -l                # F4: works: ./my file.txt
rm 'my file.txt'
# xargs splits on spaces, so one name with a space becomes two arguments
# -print0 ends each name with a NUL byte and xargs -0 splits only on NUL, which never appears in a file name
```

- **F5.** Do the same job as F1 with `find ... -exec wc -l {} +`. When would you still prefer `xargs`?

```bash
find src -name '*.cs' -exec wc -l {} +                     # F5: the same output as F1
# {} + passes all found files to one wc, like xargs; with {} \; wc would run once per file
# prefer xargs when the list does not come from find, or to run jobs in parallel with -P
```

## Part G: log analysis

- **G1.** The **top 10 error messages**: the text after the duration on `ERROR` lines, with counts, most frequent first.

```bash
grep ERROR app.log | cut -d' ' -f7- | sort | uniq -c | sort -rn | head -10   # G1: 20 Timeout calling payment gateway, 19 SqlException, 18 NullReferenceException, 16 Unhandled exception
# -f7- keeps field 7 up to the end of the line: the whole message, spaces included
# there are only 4 different messages, so head -10 shows all of them
```

- **G2.** **Requests per minute**: the three busiest minutes.

```bash
cut -c12-16 app.log | sort | uniq -c | sort -rn | head -3  # G2: 18 at 10:58, 18 at 10:20, 16 at 10:09
# -c12-16 cuts characters 12 to 16, the HH:MM part of 2026-12-01T10:58:09
```

- **G3.** The **slowest endpoints**: normalise the paths, then show the three with the highest average duration (in ms).

```bash
sed -E 's#/(items|orders|users)/[0-9]+#/\1/ID#' app.log |
  awk '{p=$4; ms=$6+0; s[p]+=ms; n[p]++} END {for (p in s) printf "%.0f %s\n", s[p]/n[p], p}' |
  sort -rn | head -3                                       # G3: 211 /api/users/ID, 192 /weatherforecast, 189 /health
# sed normalises the paths as in D7, awk keeps a total and a count per path
# the average is total / count, printf %.0f rounds it to a whole number
```

- **G4.** Count the requests per status code.

```bash
awk '{n[$5]++} END {for (s in n) print s, n[s]}' app.log | sort   # G4: 200 458, 404 69, 500 73
# the status code is field 5; the same counts as the levels, because each level has one status code
```

- **G5.** The share of requests that were errors, as a percentage with one decimal.

```bash
awk '{t++} $2=="ERROR" {e++} END {printf "%.1f%%\n", 100*e/t}' app.log   # G5: 12.2%
# t counts every line, e only the ERROR lines; %.1f prints one decimal and %% prints a literal %
```

- **G6.** The five slowest single requests (time, level, path, duration).

```bash
sort -k6,6 -nr app.log | head -5 | cut -d' ' -f1,2,4,6    # G6: 1574ms, 1571ms, 1552ms, 1510ms, 1423ms
# -k6,6 sorts on field 6 only, -n reads the leading number of 1574ms, -r puts the slowest first
# cut keeps time, level, path and duration
```

- **G7.** The three busiest minutes for `ERROR` lines only.

```bash
grep ERROR app.log | cut -c12-16 | sort | uniq -c | sort -rn | head -3   # G7: 5 at 10:48, then 3 at 10:49 and 10:32
# the same as G2, with grep ERROR in front
# 8 minutes have 3 errors, so which two of them follow 10:48 is a tie
```

- **G8.** Build one command that prints a summary: total lines, errors, warnings and the slowest duration. Use `awk` only.

```bash
awk '{t++; if ($2=="ERROR") e++; if ($2=="WARN") w++; ms=$6+0; if (ms>max) max=ms}
     END {print "total", t, "errors", e, "warnings", w, "slowest", max "ms"}' app.log
# G8: total 600 errors 73 warnings 69 slowest 1574ms
# one pass over the file: counters for each total, and max keeps the highest duration seen so far
```

## Part H: process substitution

- **H1.** Use `diff <(...) <(...)` to compare the sorted names of `people.csv` (without header) with the sorted lines of `notes.txt`. Why can you not use `|` here?

```bash
diff <(cut -d, -f1 people.csv | tail -n +2 | sort) <(sort notes.txt)   # H1: 1,7c1,7: all 7 lines differ
# <(...) runs the command and hands its output to diff as a file name, such as /dev/fd/63
# diff needs two inputs, a pipe gives it only one stream (stdin)
```

- **H2.** Count the `ERROR` lines with `wc -l <(grep ERROR app.log)`. What name does `wc` print, and why?

```bash
wc -l <(grep ERROR app.log)                                # H2: 73 /dev/fd/63
# the shell replaces <(...) with the path of a pipe it opened, so wc only sees the name /dev/fd/63
```

- **H3.** Use `comm -12` with two process substitutions to list the API areas (`/api/items`, ...) that appear in both the log and the list `/api/items` and `/api/zzz`.

```bash
comm -12 <(grep -o '/api/[a-z]*' app.log | sort -u) <(printf '/api/items\n/api/zzz\n' | sort)   # H3: /api/items
# comm compares two sorted files: column 1 only in the first, 2 only in the second, 3 in both
# -12 hides columns 1 and 2, so only the lines in both are left
```

- **H4.** Count the `ERROR` lines with a counter in a `while read` loop fed by a pipe. Print the counter after the loop. Is it right?

```bash
n=0; grep ERROR app.log | while read -r l; do n=$((n+1)); done; echo "pipe: $n"   # H4: pipe: 0, wrong
# each part of a pipe runs in a subshell, so the loop counts in its own copy of n
# that copy is lost when the pipe ends, and your shell still has n=0
```

- **H5.** Repeat H4, feeding the loop with `< <(grep ERROR app.log)`. Explain the difference.

```bash
n=0; while read -r l; do n=$((n+1)); done < <(grep ERROR app.log); echo "procsub: $n"   # H5: procsub: 73
# < <(...) feeds the loop from a redirect instead of a pipe, so the loop runs in your own shell and keeps n
# only grep runs in the background
```

- **H6.** Print the level and the duration side by side with `paste <(...) <(...)` for the first three lines.

```bash
paste -d' ' <(cut -d' ' -f2 app.log | head -3) <(cut -d' ' -f6 app.log | head -3)   # H6: ERROR 1390ms, INFO 104ms, INFO 44ms
# paste joins line 1 of each input, then line 2, and so on; -d' ' puts a space between them
```

## Quick reference

All answers as one list of commands.

```bash
cd ~/tmp/pipes-lab

# Part A
date > out.txt; hostname >> out.txt; cat out.txt           # A1: > overwrites, >> appends
ls /nonexistent 2> err.txt                                 # A2: only stdout would show; nothing appears
ls /nonexistent /tmp > out.txt 2> err.txt                  # A3: out.txt has the /tmp listing, err.txt the error
ls /nonexistent /tmp > all.txt 2>&1                        # A4: both streams in one file
ls /nonexistent /tmp &> all2.txt                           # A4: the short form
find /etc -name '*.conf' 2>/dev/null | wc -l               # A5
ls /usr/bin | tee bins.txt | wc -l                         # A6: bins.txt gets the same lines wc counts
echo "extra" | tee -a bins.txt > /dev/null                 # A6: -a appends
wc -w <<< "one two three"                                  # A7: prints 3
cat <<'EOF' > hello.txt
Hello $HOME
EOF
cat hello.txt                                              # A7: quoted EOF, so $HOME stays literal
wc -l app.log; wc -l < app.log                             # A8: the first prints "600 app.log", the second only "600":
                                                           #     with < the shell opens the file, so wc does not know its name
cp notes.txt n2.txt; sort n2.txt > n2.txt; wc -c < n2.txt  # A9: 0 bytes. The shell truncates n2.txt before sort reads it.
sort -o n2.txt n2.txt                                      # A9: safe, or use a temporary file
ls /nonexistent | wc -l; echo $?                           # A10: $? is the status of the last stage only (wc: 0)
ls /nonexistent | wc -l; echo "${PIPESTATUS[@]}"           # A10: 2 0, one status per stage
set -o pipefail                                            # A10: now the whole pipeline fails if any stage fails

# Part B
grep -i linux notes.txt                                    # B1
grep -in todo notes.txt                                    # B2
grep -vic todo notes.txt                                   # B3: 5 (-c counts, -v inverts, -i ignores case)
grep -w the notes.txt                                      # B4: only "the end": matching is case sensitive without -i
grep -rn TODO src                                          # B5
grep -rn --include='*.cs' TODO src                         # B6
grep -rl TODO src                                          # B6: -l prints only file names
grep -riE 'todo|fixme' src | wc -l                         # B7: 4
grep -oE ' [45][0-9]{2} ' app.log | sort | uniq -c         # B8: 69 for 404, 73 for 500
grep -B1 -A1 -m1 ERROR app.log                             # B9: -m1 stops after the first match
grep -c '^2026-12-01T10:5' app.log                         # B10: ^ anchors at the start of the line
echo "hello world" | tr a-z A-Z                            # B11
echo "a1b2c3" | tr -d 0-9
echo "a   b    c" | tr -s ' '
cut -d, -f1,3 people.csv                                   # B12
cut -d' ' -f2 app.log | head -2
wc notes.txt                                               # B13: lines, words, bytes (7 21 116)
{ head -c 64 /dev/urandom; printf '\n==== secret42\n'; head -c 64 /dev/urandom; } > mixed.bin
strings mixed.bin | grep -E '={2,}'                        # B14: strings drops the binary noise, grep keeps the line with ==
echo '==== secret42' | grep -oP '={2,}\s*\K\S+'            # B15: \K discards everything matched so far, so only secret42 is printed
echo '==== secret42' | sed -E 's/^=+ *//'                  # B15: or strip the leading = and spaces with sed
echo 'hello linux' | base64 > encoded.txt                  # B16: aGVsbG8gbGludXgK
base64 -d encoded.txt                                      # B16: hello linux
echo 'SGVsbG8gTGludXg=' | base64 -d; echo                  # B17: Hello Linux (the file's trailing newline is part of the data, so it is part of the encoding)
echo -n 'hello linux' | base64                             # B17: aGVsbG8gbGludXg= (without -n, echo adds a newline that changes the encoded output)
echo 'Hello Linux' | tr 'A-Za-z' 'N-ZA-Mn-za-m'            # B18: Uryyb Yvahk
echo 'Uryyb Yvahk' | tr 'A-Za-z' 'N-ZA-Mn-za-m'            # B18: Hello Linux (the alphabet has 26 letters, so rotating by 13 twice returns the original)

# Part B2
grep 't.e' notes.txt                                       # R1: the end
grep -c '.' app.log                                        # R2: 600
grep -c '\.' app.log                                       # R2: 0
grep -c 'ms$' app.log                                      # R3: 458
grep '^[A-D]' people.csv                                   # R4: Anna, Ben, Carla, David
grep '^[^A-Z]' notes.txt                                   # R5: linux is everywhere, todo: learn sed, the end
grep '^[[:upper:]]' notes.txt                              # R6: Linux is fun, TODO: learn awk, Pipes connect commands, The quick brown fox
grep '[[:punct:]]' notes.txt                               # R6: the two lines with a colon
grep -c '[[:digit:]]' people.csv                           # R6: 7, every line but the header
grep -rE 'TODO:? ' src                                     # R7: all three TODO lines
printf 'ac\nabc\nabbbc\nadc\n' | grep 'ab*c'               # R8: ac, abc, abbbc
grep -c 'ERROR.*/api/users' app.log                        # R8: 16
grep -cE ' [0-9]{4}ms' app.log                             # R9: 28
grep -c ' [0-9]\{4\}ms' app.log                            # R10: 28, the same as R9
printf 'a|b\nab\na\n' | grep 'a|b'                        # R10: a|b
printf 'a|b\nab\na\n' | grep -E 'a|b'                     # R10: a|b, ab, a
grep -cE '/api/(items|orders)/[0-9]+ ' app.log             # R11: 237
printf '555-1234\n5551234\n555-12345\n(555) 123-4567\n12-3456\n' | grep -E '^[0-9]{3}-[0-9]{4}$'   # R12: 555-1234

# Part C
sort notes.txt                                             # C1: depends on the locale: with LC_ALL=C all upper case comes first, in en_US.UTF-8 they are mixed
printf '10\n9\n100\n' | sort                               # C2: 10, 100, 9 (text order)
printf '10\n9\n100\n' | sort -n                            # C2: 9, 10, 100 (numeric)
tail -n +2 people.csv | sort -t, -k4 -n | tail -1          # C3: Felix,dev,Hamburg,5900
printf 'a\nb\na\n' | sort -u                               # C4: a, b
printf 'a\nb\na\n' | sort | uniq -c                        # C4: 2 a, 1 b
printf 'a\nb\na\n' | sort | uniq -d                        # C4: a
printf 'a\nb\na\n' | uniq                                  # C5: nothing is collapsed, because the two a are not neighbours
cut -d' ' -f2 app.log | sort | uniq -c | sort -rn          # C6: 458 INFO, 73 ERROR, 69 WARN
printf '1K\n1M\n1G\n' | sort -hr                           # C7: 1G, 1M, 1K
printf 'a\nb\na\nc\n' | sort | uniq -u                     # C8: b, c (-u keeps only lines that occur once; sort puts duplicates next to each other, uniq only compares neighbours)

# Part D
sed -n '2s/linux/Linux/p' notes.txt                        # D1: or: sed 's/linux/Linux/' notes.txt | sed -n 2p
sed -n '6s/o/0/gp' notes.txt                               # D2: line 1 has no o, so use line 6; without g only the first o per line changes
sed -n '2,4p' notes.txt                                    # D3
sed '/TODO/d' notes.txt                                    # D4: "todo: learn sed" stays: case sensitive
cp notes.txt n3.txt; sed -i.bak 's/fun/great/' n3.txt      # D5
diff n3.txt n3.txt.bak
sed -E 's/([0-9]+)ms/\1 ms/' app.log | head -1             # D6
sed -E 's#/(items|orders|users)/[0-9]+#/\1/ID#' app.log | cut -d' ' -f4 | sort | uniq -c   # D7
sed -n '/ERROR/p' app.log                                  # D8

# Part E
awk '{print $2}' app.log | sort | uniq -c                  # E1
awk -F, 'NR>1 {print $1, $4}' people.csv | head -2         # E2: NR>1 skips the header
awk -F, 'NR>1 {sum+=$4} END {print sum, sum/(NR-1)}' people.csv   # E3: 35300 5042.86
awk -F, 'NR>1 {c[$2]++} END {for (t in c) print t, c[t]}' people.csv | sort            # E4
awk -F, 'NR>1 {s[$2]+=$4} END {for (t in s) printf "%s %.0f\n", t, s[t]}' people.csv | sort   # E5
awk '$6+0 > 1500' app.log                                  # E6: awk reads the leading number of "1585ms" when you add 0
awk '$2=="ERROR" && $6+0 > 1000 {n++} END {print n}' app.log   # E7
awk 'BEGIN {print "start"} END {print NR " lines"}' app.log    # E8: NR holds the last line number, 600
awk '{print NF}' app.log | sort -n | uniq -c               # E9: 458 lines with 6 fields; the message adds words on WARN (8) and ERROR (9 or 10)

# Part F
find src -name '*.cs' | xargs wc -l                        # F1
echo a b c | xargs -n 1                                    # F2
find src -name '*.cs' | xargs -I{} echo file:{}            # F3
touch 'my file.txt'
find . -name 'my*' | xargs ls                              # F4: fails, "my" and "file.txt" are two arguments
find . -name 'my*' -print0 | xargs -0 ls -l                # F4: NUL separated, safe
rm 'my file.txt'
find src -name '*.cs' -exec wc -l {} +                     # F5: the same without a pipe. Prefer xargs when the
                                                           #     input is not from find, or for -P parallel runs.

# Part G
grep ERROR app.log | cut -d' ' -f7- | sort | uniq -c | sort -rn | head -10          # G1: 4 messages, 16 to 20 each
cut -c12-16 app.log | sort | uniq -c | sort -rn | head -3                           # G2: 18 at 10:58 and at 10:20, 16 at 10:09
sed -E 's#/(items|orders|users)/[0-9]+#/\1/ID#' app.log |
  awk '{p=$4; ms=$6; sub(/ms/,"",ms); s[p]+=ms; n[p]++}
       END {for (p in s) printf "%.0f %s\n", s[p]/n[p], p}' | sort -rn | head -3    # G3
awk '{n[$5]++} END {for (s in n) print s, n[s]}' app.log | sort                      # G4: 200 458, 404 69, 500 73
awk '{t++} $2=="ERROR" {e++} END {printf "%.1f%%\n", 100*e/t}' app.log               # G5: 12.2%
sort -k6,6 -nr app.log | head -5 | cut -d' ' -f1,2,4,6                              # G6: -k6,6 sorts on the duration field only
grep ERROR app.log | cut -c12-16 | sort | uniq -c | sort -rn | head -3              # G7
awk '{t++; if ($2=="ERROR") e++; if ($2=="WARN") w++; ms=$6+0; if (ms>max) max=ms}
     END {print "total", t, "errors", e, "warnings", w, "slowest", max "ms"}' app.log   # G8

# Part H
diff <(cut -d, -f1 people.csv | tail -n +2 | sort) <(sort notes.txt)   # H1: diff needs two files, a pipe gives it one stream
wc -l <(grep ERROR app.log)                                # H2: prints "73 /dev/fd/63": the substitution is a file name
comm -12 <(grep -o '/api/[a-z]*' app.log | sort -u) <(printf '/api/items\n/api/zzz\n' | sort)   # H3: /api/items
n=0; grep ERROR app.log | while read -r l; do n=$((n+1)); done; echo "pipe: $n"       # H4: 0, wrong
n=0; while read -r l; do n=$((n+1)); done < <(grep ERROR app.log); echo "procsub: $n"  # H5: 73
# H4/H5: each side of a pipe runs in a subshell, so the loop's n is lost when the pipe ends.
#        With < <(...) the loop runs in your shell and keeps n.
paste -d' ' <(cut -d' ' -f2 app.log | head -3) <(cut -d' ' -f6 app.log | head -3)        # H6
```
