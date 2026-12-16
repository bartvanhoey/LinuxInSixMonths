[← Week 3 notes](week-03-journal.md)

# Week 3 notes - Chapter 20: Text Processing

On Linux, almost everything is text: config files, logs, command output, source code and CSV exports. This chapter covers the small tools that take text in, change it and pass it on. Each one does one job, and a pipe joins them into a bigger tool.

## Revisiting Some Old Friends

### cat

`cat` prints files, but it has a few options for showing what is normally invisible:

```bash
cat -A file    # show tabs as ^I and line ends as $ (trailing spaces become visible)
cat -n file    # number every line
cat -s file    # squeeze runs of empty lines into one
cat -ns file   # both
```

`cat -A` is the quickest way to find out why a file "looks fine" and still breaks a script: a tab where you expected spaces, or Windows line endings, which show up as `^M$`.

```bash
printf 'a\tb\n' | cat -A
# a^Ib$
```

### sort

`sort` sorts lines as text by default, comparing them character by character.

```bash
sort file            # text order
sort -n file         # numeric order: 9 before 10 before 100
sort -r file         # reverse
sort -u file         # sort and drop duplicates
sort -h file         # human sizes: 10K before 2M before 1G (du -h output)
sort -o file file    # sort a file in place (sort file > file empties it)
```

Sorting on a field:

- `-t,` sets the field separator (here a comma). Without `-t`, fields are separated by blanks.
- `-k2` means "from field 2 to the end of the line", and `-k2,2` means "field 2 only". Use `-k2,2` unless you really want the rest of the line too.
- An option letter can be attached to a key: `-k2,2n` sorts field 2 numerically, and `-k3,3nr` numerically and in reverse.
- Several keys work as tie-breakers: `sort -k1,1 -k2,2n` sorts by field 1, then by field 2 as a number.

```bash
printf 'b 10\na 9\nc 100\n' | sort -k2,2n
# a 9
# b 10
# c 100
```

The locale changes the order. With `en_US.UTF-8`, upper and lower case are mixed; with `LC_ALL=C sort`, the order is byte order (A-Z before a-z), which is what you want when the result must be the same on every machine.

### uniq

`uniq` removes or counts duplicate lines, but only lines that are **next to each other**. That is why it nearly always comes after `sort`.

```bash
sort file | uniq        # one copy of each line (same as sort -u)
sort file | uniq -c     # count each line
sort file | uniq -d     # only the lines that occur more than once
sort file | uniq -u     # only the lines that occur once
```

The top-N pattern combines them: `sort | uniq -c | sort -rn | head`. It counts each value and shows the most frequent first.

## Slicing and Dicing

### cut

`cut` takes a part of each line, either by character position or by field.

```bash
cut -c1-10 file          # characters 1 to 10
cut -d: -f1 /etc/passwd  # field 1, with : as the separator (user names)
cut -d, -f1,3 data.csv   # fields 1 and 3
cut -d' ' -f7- app.log   # field 7 up to the end of the line
```

The default separator is a tab. `cut` splits on exactly one character, so two spaces in a row create an empty field. For text that is lined up with a variable number of spaces, use `awk '{print $2}'` instead, or squeeze the spaces first with `tr -s ' '`.

### paste

`paste` is the opposite of `cut`: it joins files side by side, line 1 with line 1, line 2 with line 2.

```bash
paste names.txt ages.txt          # separated by a tab
paste -d, names.txt ages.txt      # separated by a comma
paste -s -d, list.txt             # one file, all lines joined into one line: a,b,c
```

### join

`join` joins two files on a shared field, like a join between two database tables. Both files must be sorted on that field.

```bash
cat fruit.txt        cat colors.txt
# 1 apple            # 1 red
# 2 banana           # 2 yellow
# 3 cherry           # 3 dark red

join fruit.txt colors.txt
# 1 apple red
# 2 banana yellow
# 3 cherry dark red
```

By default it joins on field 1 of both files. `-1 2` and `-2 3` pick another field in file 1 or file 2, and `-t,` sets the separator. If the input is not sorted, `join` warns about it and may miss matches, so sort first: `join <(sort a) <(sort b)`.

## Comparing Text

### comm

`comm` compares two **sorted** files and prints three columns: lines only in file 1, lines only in file 2, and lines in both.

```bash
printf 'a\nb\nc\n' > one
printf 'b\nc\nd\n' > two
comm one two
# a
#         b
#         c
#     d
```

The options hide columns, which is how you normally use it:

```bash
comm -12 one two   # only lines in both files: b, c
comm -23 one two   # only lines in file 1: a
comm -13 one two   # only lines in file 2: d
```

### diff

`diff` shows how to turn file 1 into file 2. It is the tool behind `git diff`.

```bash
diff one two
# 1d0      delete line 1 of file 1 ...
# < a      ... which is "a"
# 3a3      after line 3 of file 1, add line 3 of file 2 ...
# > d      ... which is "d"
```

The default format is hard to read. The **unified** format (`-u`) is what Git uses and what most people mean by "a diff":

```bash
diff -u one two
# --- one
# +++ two
# @@ -1,3 +1,3 @@
# -a
#  b
#  c
# +d
```

`-` lines are only in the old file, `+` lines only in the new one, and lines with a space are context. `@@ -1,3 +1,3 @@` means "3 lines from line 1 in the old file, 3 lines from line 1 in the new file".

Useful options: `-r` compares two directories recursively, `-q` only says whether files differ, `-w` ignores whitespace. The exit status is 0 when the files are the same and 1 when they differ, so `diff` also works as a test in a script.

### patch

`patch` applies a diff to a file. One person makes a diff, another person applies it, and only the changes have to be sent instead of whole files.

```bash
diff -u one two > fix.diff   # record the changes
patch one < fix.diff         # apply them: one now has the same content as two
patch -R one < fix.diff      # undo (reverse) the patch
```

For directories, make the diff with `diff -Naur old_dir new_dir > fix.diff` and apply it from inside the old directory with `patch -p1 < fix.diff`. `-p1` strips the first directory name from the paths in the diff.

## Editing on the Fly

### tr

`tr` (translate) replaces or deletes single characters. It only reads stdin, so feed it with a pipe or `<`.

```bash
echo 'hello world' | tr a-z A-Z          # HELLO WORLD
tr '[:lower:]' '[:upper:]' < file        # the same, locale-safe
tr -d '\r' < windows.txt > unix.txt      # delete carriage returns (Windows line endings)
echo 'hello   world' | tr -s ' '         # squeeze repeated spaces: hello world
echo 'Secret' | tr 'A-Za-z' 'N-ZA-Mn-za-m'   # ROT13: Frperg (run it again to decode)
```

Each character in the first set is replaced by the character at the same position in the second set. `tr` works on characters, not words: `tr 'cat' 'dog'` replaces every c with d, every a with o and every t with g.

### sed

`sed` (stream editor) edits text as it flows past, line by line. Each command has the form `address command`: the address picks the lines, the command says what to do with them. Without an address, the command runs on every line.

Substitution is the command you use most:

```bash
sed 's/old/new/' file          # replace the first "old" on each line
sed 's/old/new/g' file         # replace every "old" on each line (g = global)
sed 's/old/new/2' file         # replace only the second "old" on each line
sed 's#/api/#/v1/#' file       # any character can be the delimiter, handy for paths
```

Addresses:

```bash
sed -n '5p' file               # print line 5 only (-n stops the automatic printing)
sed -n '2,4p' file             # lines 2 to 4
sed -n '/ERROR/p' file         # lines that match a regex (like grep)
sed '/^#/d' file               # delete comment lines
sed '1d' data.csv              # delete the first line (a header)
sed '$d' file                  # delete the last line
sed '/start/,/end/d' file      # delete from a line matching start to one matching end
sed '3s/a/b/' file             # substitute on line 3 only
```

Back-references: with `-E` (extended regexes), parentheses capture part of the match and `\1`, `\2` put it back.

```bash
echo '1390ms' | sed -E 's/([0-9]+)ms/\1 ms/'              # 1390 ms
echo 'Doe, John' | sed -E 's/(.*), (.*)/\2 \1/'           # John Doe
sed -E 's#/api/(items|users)/[0-9]+#/api/\1/ID#' app.log  # normalise ids in paths
```

`&` in the replacement stands for the whole match: `sed 's/[0-9]\+/[&]/'` puts brackets around the first number.

Several commands in one run: `sed -e 's/a/b/' -e 's/c/d/' file`, or separate them with `;`: `sed 's/a/b/; s/c/d/' file`.

Editing files:

- Without `-i`, `sed` never changes the file, it only prints the result. Always run it that way first.
- `sed -i 's/old/new/g' file` edits the file in place.
- `sed -i.bak 's/old/new/g' file` keeps the original as `file.bak`. There is no space between `-i` and `.bak`.

### aspell

`aspell` is an interactive spell checker. It is not installed on Ubuntu by default: `sudo apt install aspell aspell-en`.

```bash
aspell check notes.txt               # walk through the file and fix mistakes interactively
aspell -H check page.html            # HTML mode: skip the tags
cat notes.txt | aspell list          # only print the misspelled words, no editing
```

`aspell check` saves the original as `notes.txt.bak`. `aspell list` is the non-interactive mode, so it fits in a pipe: `aspell list < notes.txt | sort -u` gives a list of unknown words.

## Summing Up

| Job | Tool |
| --- | --- |
| Show hidden characters, number lines | `cat -A`, `cat -n` |
| Sort lines, or sort on a field | `sort`, `sort -t, -k2,2n` |
| Remove or count duplicates | `sort -u`, or `sort` then `uniq -c` |
| Take columns out | `cut` (one-character separator) or `awk` (any whitespace) |
| Put columns side by side | `paste` |
| Combine two files on a shared key | `join` (sorted input) |
| Lines in both files, or in only one | `comm` (sorted input) |
| Show changes between files | `diff -u` |
| Apply changes from a diff | `patch` |
| Replace or delete single characters | `tr` |
| Replace text, delete lines, select lines | `sed` |
| Check spelling | `aspell` |
