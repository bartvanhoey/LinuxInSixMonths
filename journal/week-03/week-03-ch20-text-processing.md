[← Week 3 notes](week-03-journal.md)

# Week 3 notes - Chapter 20: Text Processing

| Command  | What it does                                      |
| -------- | ------------------------------------------------- |
| `cat`    | Concatenate files and print on standard output    |
| `sort`   | Sort lines                                        |
| `uniq`   | Report or omit repeated lines                     |
| `cut`    | Remove sections from each line                    |
| `paste`  | Merge lines of files                              |
| `join`   | Join lines of two files on a common field         |
| `comm`   | Compare two sorted files line by line             |
| `diff`   | Compare files line by line                        |
| `patch`  | Apply a diff file to an original                  |
| `tr`     | Translate or delete characters                    |
| `sed`    | Stream editor for filtering and transforming text |
| `aspell` | Interactive spell checker                         |

## cat

`cat` reads standard input when you give it no file. Redirect its output to a file, and whatever you type ends up in that file:

```bash
cat > foo.txt     # create (or overwrite!) foo.txt
cat >> foo.txt    # append to foo.txt instead
```

Type your text, press **Enter** to finish the last line, then press **Ctrl+D** once to save the file and get the prompt back.

Ctrl+D does not mean "close". It means **end of input** (EOF), and it goes to whichever program is reading the keyboard at that moment:

```text
$ cat > foo.txt     ← cat is now reading the keyboard
hello⏎
^D                  ← EOF goes to cat → cat ends, file saved
$                   ← bash is reading the keyboard again
^D                  ← EOF goes to bash → bash exits → terminal closes
```

At an empty prompt, bash treats EOF the same way it treats the end of a script: it exits. The terminal window only exists to show that shell, so it closes too. You may see `exit` flash on the screen just before it does.

Common ways to close the terminal by accident:

- **Pressing Ctrl+D more than once.** If the cursor is still at the end of a line of text, the first Ctrl+D only sends that line to `cat`. Press Enter first, then Ctrl+D once.
- **Forgetting the `>`.** `cat foo.txt` tries to *read* `foo.txt`, fails with `No such file or directory` and returns to the prompt at once. The next Ctrl+D then goes to bash.

To be sure `cat` is running, try `cat` on its own: every line you type is printed back until you press Ctrl+D.

To write a file without Ctrl+D, use a here-document:

```bash
cat > foo.txt << 'EOF'
first line
second line
EOF
```

### Stop Ctrl+D from Closing the Shell: `set -o ignoreeof`

```bash
set -o ignoreeof          # bash now prints: Use "exit" to leave the shell.
set -o | grep ignoreeof   # check: ignoreeof  on
```

Add the line to `~/.bashrc` to make it permanent, then open a new terminal or run `source ~/.bashrc`. Ctrl+D still ends `cat`; only an EOF at the bash prompt is ignored. Git Bash on Windows has its own `~/.bashrc`, separate from the one in WSL2, so add the line there as well.

## sort

`sort` prints lines in order. The original file is not changed.

```bash
sort fruit.txt                  # apple, apple, banana, cherry
sort -r fruit.txt               # reverse order
sort -u fruit.txt               # apple, banana, cherry   ← duplicates removed
sort -n nums.txt                # 2, 9, 10, 100           ← -n: as numbers (plain sort gives 10, 100, 2, 9)
du -h * | sort -h               # 2K, 512M, 1G            ← -h: human-readable sizes
sort -t, -k2,2n people.csv      # bob,25 / dave,25 / ...  ← -t delimiter, -k field: by age
sort -o fruit.txt fruit.txt     # sort a file in place
```

Count how often each line occurs, most frequent first. `uniq` only removes duplicates that sit next to each other, so sort first:

```bash
sort fruit.txt | uniq -c | sort -nr
#       2 apple
#       1 cherry
#       1 banana
```

Sort on part of a field with `-k field.char`. The dates in `distros.txt` are `MM/DD/YYYY` (year at character 7, month at 1, day at 4), so this sorts by year, then month, then day, newest first. `n` reads digits up to the `/`, `b` ignores leading blanks, `r` reverses:

```bash
sort -k 3.7nbr -k 3.1nbr -k 3.4nbr distros.txt > distros-by-date.txt
```

Watch out:

- Write `-k2,2`, not `-k2`: `-k2` sorts on everything from field 2 to the end of the line.
- `sort file > file` leaves you with an empty file, because the shell empties it before `sort` reads it. Use `-o` instead.

## cut

The `cut` program is used to extract a section of text from a line and output the extracted section to standard output.

```bash
cut -f3 distros.txt             # field 3; fields are split on a tab by default
cut -d, -f1,3 people.csv        # alice,Gent        ← -d sets the delimiter
cut -d, -f2- people.csv         # 30,Gent           ← field 2 to the end
cut -c1-4 <<< "2026-12-16"      # 2026              ← -c: characters 1 to 4
```

Combine `cut` with `sort` and `uniq` to count the releases per year in `distros.txt` (the date is field 3, the year is characters 7-10 of it):

```bash
cut -f 3 distros.txt | cut -c 7-10 | sort | uniq -c
#       6 2006
#       5 2007
#       5 2008
```

Watch out:

- The delimiter is exactly one character, so for text separated by several spaces use `awk '{print $2}'`.
- Lines without the delimiter are printed whole. Add `-s` to skip them.
- `cut` can't reorder fields: `-f3,1` prints the same as `-f1,3`.
- `^I` copied from `cat -A` output is text, not a tab. Check with `od -c` (a real tab shows as `\t`) and fix with `sed -i 's/\^I/\t/g; s/\$$//' file`.

## paste

`paste` is the opposite of `cut`: it glues files together side by side, line 1 next to line 1, line 2 next to line 2, separated by a tab.

```bash
paste names.txt ages.txt        # alice   30 / bob   25     ← columns separated by a tab
paste -d, names.txt ages.txt    # alice,30 / bob,25         ← -d sets the separator
paste -s names.txt              # alice   bob               ← -s: all lines of a file on one line
paste -sd, names.txt            # alice,bob
```

Split `distros.txt` with `cut`, then glue it back with the date first:

```bash
cut -f1,2 distros.txt > distros-versions.txt
cut -f3 distros.txt > distros-dates.txt
paste distros-dates.txt distros-versions.txt
# 12/07/2006  SUSE  10.2
# 11/25/2008  Fedora  10
```

Watch out:

- `paste` matches lines by position, not by content. To match on a common field, use `join`.
- If one file is shorter, its missing lines are left empty.

## join

`join` is like `paste`, but it matches lines on a common field instead of by position, like a database join. By default it joins on field 1, split on whitespace. Both files must be sorted on that field.

```bash
# ages.txt: alice 30 / bob 25 / carol 35      cities.txt: alice Gent / bob Brussel / dave Antwerpen
join ages.txt cities.txt        # alice 30 Gent / bob 25 Brussel   ← only names found in both files
join -a1 ages.txt cities.txt    # ... / carol 35                   ← -a1: also unmatched lines of file 1
join -v1 ages.txt cities.txt    # carol 35                         ← -v1: only unmatched lines of file 1
join -t, a.csv c.csv            # alice,30,Gent                    ← -t sets the delimiter
join -1 2 -2 1 f1 f2            # join field 2 of file 1 on field 1 of file 2
```

Watch out:

- Unsorted input gives `join: input is not in sorted order` and missing lines. Sort both files first: `join <(sort f1) <(sort f2)`.

## comm

`comm` compares two sorted files line by line and prints three columns: lines only in file 1, lines only in file 2, and lines in both. `-1`, `-2` and `-3` hide those columns.

```bash
# file1.txt: a b c d      file2.txt: b c d e   (one item per line)
comm file1.txt file2.txt        # a / (tab) e / (tab)(tab) b c d   ← three columns
comm -12 file1.txt file2.txt    # b c d                            ← only lines in both
comm -23 file1.txt file2.txt    # a                                ← only in file 1
comm -13 file1.txt file2.txt    # e                                ← only in file 2
```

Watch out:

- Like `join`, `comm` needs sorted input, otherwise you get `comm: file 1 is not in sorted order`. Use `comm <(sort f1) <(sort f2)`.

## diff

`diff` compares two files line by line and prints what must change to turn file 1 into file 2. Unlike `comm`, the files don't need to be sorted.

```bash
# file1.txt: a b c d      file2.txt: b c d e   (one item per line)
diff file1.txt file2.txt        # 1d0 < a / 4a4 > e            ← default format: d = delete, a = add
diff -u file1.txt file2.txt     # unified format, see below    ← the format git and patch use
diff -q file1.txt file2.txt     # Files file1.txt and file2.txt differ
diff -r dir1 dir2               # compare two directories
```

The unified format (`-u`) marks removed lines with `-`, added lines with `+`, and shows unchanged lines around them as context:

```text
--- file1.txt
+++ file2.txt
@@ -1,4 +1,4 @@
-a
 b
 c
 d
+e
```

Watch out:

- `diff` exits with status 1 when the files differ, which is not an error. Scripts can use it: `diff -q a b > /dev/null || echo "changed"`.

## tr

`tr` translates or deletes characters. It replaces each character in set 1 with the character at the same position in set 2.

```bash
echo "hello world" | tr a-z A-Z             # HELLO WORLD          ← lowercase to uppercase
echo "a,b,c" | tr , '\n'                    # a / b / c            ← commas to newlines
echo "hello   world" | tr -s ' '            # hello world          ← -s squeezes repeats into one
echo "hello" | tr -d l                      # heo                  ← -d deletes characters
echo "tel: 0470-12 34 56" | tr -cd '0-9\n'  # 0470123456           ← -c: everything except digits
tr -d '\r' < windows.txt > linux.txt        # remove Windows line endings (\r)
```

Watch out:

- `tr` only reads standard input, never a file name: `tr a-z A-Z file.txt` gives `tr: extra operand`. Use `tr a-z A-Z < file.txt`.
- `tr` works on single characters, not words: `tr cat dog` replaces every `c` with `d`, `a` with `o` and `t` with `g`. To replace words, use `sed 's/cat/dog/g'`.

## sed

`sed` is a stream editor: it reads text line by line, applies editing commands, and prints the result. The most used command is `s/old/new/` (substitute).

```bash
echo "cat cat" | sed 's/cat/dog/'           # dog cat              ← first match on each line
echo "cat cat" | sed 's/cat/dog/g'          # dog dog              ← g: every match
sed -n '2p' file.txt                        # print only line 2    ← -n: print nothing unless told
sed -n '1,2p' file.txt                      # print lines 1 to 2
sed '/^#/d' config.conf                     # delete comment lines
sed -i.bak 's/x/y/' file.txt                # edit the file in place, keep file.txt.bak
```

With `-E` (extended regexes), `( )` captures a part of the match and `\1`, `\2`, ... insert it again. This turns the `MM/DD/YYYY` dates in `distros.txt` into `YYYY-MM-DD`:

```bash
sed -E 's#([0-9]{2})/([0-9]{2})/([0-9]{4})#\3-\1-\2#' distros.txt   # 12/07/2006 → 2006-12-07
```

Watch out:

- Without `-i`, `sed` never changes the file; it only prints the result. Try the command without `-i` first, then add it.
- The character after `s` is the delimiter. When the text contains `/` (paths, dates), pick another one such as `#` or `|`, as in the date example.

## aspell

`aspell` is an interactive spell checker. It is often not installed by default: `sudo apt install aspell aspell-en`.

```bash
aspell check foo.txt              # walk through every misspelled word and pick a fix
aspell list < foo.txt             # only print the misspelled words, one per line
aspell -H check page.html         # -H: HTML mode, skips the tags
aspell --lang=nl check foo.txt    # another language (needs aspell-nl)
```

In `aspell check`, type the number of a suggestion to replace the word, `i` to ignore it, `a` to add it to your personal dictionary, or `x` to save and quit.

Watch out:

- `aspell check` changes the file directly, but keeps the original as `foo.txt.bak`. Add `--dont-backup` to skip the backup.
