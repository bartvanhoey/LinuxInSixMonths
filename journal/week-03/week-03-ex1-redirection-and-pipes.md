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

- [x] A3. Run `ls /nonexistent /tmp` so that stdout goes to `out.txt` and stderr goes to `err.txt`, in one command. What is in each file?

```bash
ls /nonexistent /tmp > out.txt 2> err.txt
cat out.txt
cat err.txt
```

`out.txt` holds the `/tmp` listing (stdout, overwriting A1's content); `err.txt` holds only `ls: cannot access '/nonexistent': No such file or directory` (stderr).

- [x] A4. Send both streams of the same command to one file, once with `2>&1` and once with `&>`.

```bash
ls /nonexistent /tmp > combined.txt 2>&1
cat combined.txt
ls /nonexistent /tmp &> combined.txt
cat combined.txt
```

- [x] A5. Count the `.conf` files under `/etc` without the permission-denied noise.

```bash
find /etc -type f -name '*.conf' 2>/dev/null | wc -l
```

With `-type f` I get 91; without it, 131. The 40 extra are mostly symlinks with a `.conf` name, such as `/etc/resolv.conf` (a link in WSL) and the files in `/etc/fonts/conf.d/`. `-type f` counts only regular files.

- [x] A6. Run `ls /usr/bin | tee bins.txt | wc -l`. How many lines went into `bins.txt`? Then use `tee -a` to add a line to it.

```bash
ls /usr/bin | tee bins.txt | wc -l       # 1178
wc -l bins.txt                           # 1178 bins.txt
echo "my extra line" | tee -a bins.txt   # also prints the line on screen
wc -l bins.txt                           # 1179 bins.txt
```

`tee` writes every line to `bins.txt` and passes the same lines on to `wc -l`, so the file holds exactly the count `wc` prints. `tee -a` appends, like `>>`; plain `tee` would overwrite the file, like `>`.

- [x] A7. Count the words in the text `one two three` with a here-string.

```bash
wc -w <<< "one two three"   # 3
```

- [x] A8. Compare `wc -l app.log` with `wc -l < app.log`. What differs, and why?

```bash
wc -l app.log     # 600 app.log
# wc gets the filename as an argument.
# It opens the file itself, so it knows the name and prints it after the count.

wc -l < app.log   # 600
# The shell opens app.log and connects it to wc's standard input before wc starts.
# wc never sees a filename. It just reads an anonymous stream, so it prints only the number.
```

- [x] A9. Copy `notes.txt` to `n2.txt`, then run `sort n2.txt > n2.txt`. What is in `n2.txt` afterwards, and why? How do you sort a file in place safely?

```bash
cp notes.txt n2.txt
sort n2.txt > n2.txt # empty

# When you run sort n2.txt > n2.txt, this happens in order:
# 1. the shell sees > n2.txt and opens the file for writing, and empties the file to 0 bytes right away
# 2. only then the shell starts sort n2.txt
# 3. sort opens n2.txt but file already empty ...
# 4. sort writes its sorted output ... nothing ... into n2.txt

# SOLUTION:
sort -o n2.txt n2.txt
```

- [x] A10. Write the line `Hello $HOME` to `hello.txt` with a here-document whose marker is quoted (`<<'EOF'`), and show the file. Then repeat it with an unquoted `EOF`. What differs, and why?

```bash
cat <<'EOF' > hello.txt
Hello $HOME
EOF
cat hello.txt   # Hello $HOME

cat <<EOF > hello.txt
Hello $HOME
EOF
cat hello.txt   # Hello /home/user

# <<EOF feeds the lines up to the line EOF to the command's stdin, like < but with the text written inline
# with a quoted marker ('EOF') the shell takes the text literally, so $HOME stays as it is
# with an unquoted marker the shell expands $variables, $(commands) and backslashes inside the text first
# quote the marker when the text must stay as written, such as a script or a config file with $ in it
```

- [ ] A11. Run `ls /nonexistent | wc -l` and print `$?`. Run it again and print `${PIPESTATUS[@]}`. Then turn on `set -o pipefail`, run it once more and print `$?`. What does each one show, and why?

```bash

```

**Write down:** why `2>&1 > file` and `> file 2>&1` differ.

Redirections are applied left to right, and `2>&1` copies stdout's target *at that moment*: in `> file 2>&1` stdout already points to `file`, so stderr follows it there; in `2>&1 > file` stderr is pointed at the terminal first, and only stdout moves to `file` afterwards.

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
