[← Week 3 notes](week-03-journal.md)

# Week 3 notes - Chapter 7: Seeing the World as the Shell Sees It

## Pathname Expansion

Pathname expansion (also called globbing) is when the shell replaces wildcard patterns like `*`, `?` and `[...]` with the matching file and directory names before the command runs. For example, `ls *.txt` becomes `ls a.txt b.txt`.

## Tilde Expansion

When a word starts with `~`, the shell replaces it with a home directory: `~` alone becomes your own (for example, `/home/user`), and `~user` becomes that user's.

## Arithmetic Expansion

Arithmetic expansion is when the shell evaluates an integer calculation written as `$((expression))` and replaces it with the result. For example, `echo $((2 + 3 * 4))` prints `14`.

## Brace Expansion

Brace expansion is when the shell turns a pattern in curly braces into several words, either from a comma-separated list or a range. For example, `echo file-{a,b,c}.txt` prints `file-a.txt file-b.txt file-c.txt` and `echo {1..3}` prints `1 2 3`.

The text before the braces is the preamble and the text after is the postscript. Both are added to every word:

```bash
echo Front-{A,B,C}-Back
# Front-A-Back Front-B-Back Front-C-Back
```

A range works with numbers or letters, forwards or backwards. Leading zeros pad every number to the same width, and a third value sets the step:

```bash
echo {a..e}        # a b c d e
echo {Z..W}        # Z Y X W
echo {01..10}      # 01 02 03 04 05 06 07 08 09 10
echo {0..20..5}    # 0 5 10 15 20
```

Braces can be nested, and two brace patterns side by side give every combination:

```bash
echo a{A{1,2},B{3,4}}b    # aA1b aA2b aB3b aB4b
echo {a,b}{1,2}           # a1 a2 b1 b2
```

The most useful case is creating many files or folders in one command. This makes one folder per month:

```bash
mkdir {2025..2026}-{01..12}
ls
# 2025-01  2025-02  ...  2026-11  2026-12
```

Brace expansion is left alone, and the braces are printed as they are, when:

- the pattern is quoted: `echo "{a,b}"` prints `{a,b}`
- there is an unquoted space inside: `echo {a, b}` prints `{a, b}`
- there is only one item: `echo {a}` prints `{a}`

Unlike pathname expansion, brace expansion doesn't look at the files on disk. `echo {x,y}.txt` prints `x.txt y.txt` even if those files don't exist.

## Parameter Expansion

Parameter expansion is when the shell replaces a `$` followed by a variable name with the value of that variable. For example, `echo $USER` prints your user name, such as `user`.

```bash
echo $HOME       # /home/user
echo $SHELL      # /bin/bash
```

You can make your own variables. Write `name=value` with no spaces around the `=`, then read the value back with `$`:

```bash
name=Linux
echo $name              # Linux
echo "Hello, $name"     # Hello, Linux
```

A variable that doesn't exist expands to an empty string, without an error. A typo just gives an empty line:

```bash
echo $nme
# (empty line)
```

Put the name in curly braces when text follows it directly. Without them, the shell reads the extra text as part of the name:

```bash
echo "$name_notes"      # empty: the shell looks for a variable called name_notes
echo "${name}_notes"    # Linux_notes
```

To see the variables that are set, use `printenv` for the environment variables only, or `set` for all shell variables:

```bash
printenv | less
printenv USER           # user
```

The curly brace form can also change the value as it expands. A few common forms:

```bash
file=report.txt
echo ${#file}                  # 10: the length of the value
echo ${colour:-blue}           # blue: a default, used because colour is unset
echo ${file%.txt}              # report: removes .txt from the end
echo ${file/report/summary}    # summary.txt: replaces report with summary
```

## Command Substitution

Command substitution is when the shell runs a command written as `$(command)` and replaces it with that command's output. For example, `echo "Today is $(date +%A)"` prints `Today is Sunday`.

```bash
echo "Kernel: $(uname -r)"
# Kernel: 6.18.58.1-microsoft-standard-WSL2
```

The output can be used as an argument for another command. Here `which bash` finds the path of the `bash` program, and `ls -l` shows the details of that file:

```bash
ls -l $(which bash)
# -rwxr-xr-x 1 root root 1540520 Feb 13  2026 /usr/bin/bash
```

The command inside can be a whole pipeline:

```bash
file $(ls -d /usr/bin/* | grep zip)
# /usr/bin/bunzip2: symbolic link to bzip2
# /usr/bin/bzip2:   ELF 64-bit LSB pie executable, ...
```

You can store the output in a variable:

```bash
count=$(ls /etc | wc -l)
echo "There are $count entries in /etc"
# There are 172 entries in /etc
```

It is also handy for names that should hold the date, such as a backup folder:

```bash
mkdir backup-$(date +%Y-%m-%d)
ls -d backup-*
# backup-2026-12-13
```

A few details:

- The shell removes line breaks at the end of the output. `echo "[$(printf 'abc\n\n\n')]"` prints `[abc]`.
- Without double quotes, word splitting turns the line breaks inside the output into spaces. See [Double Quotes](#double-quotes).
- Inside single quotes, `$(...)` isn't run. It is printed as it is.
- Command substitutions can be nested: `echo "$(echo "nested $(echo inner)")"` prints `nested inner`.

Older scripts use backquotes instead of `$( )`. They do the same thing:

```bash
echo `date +%A`    # Sunday
```

`$( )` is easier to read and to nest, so prefer it.

## Quoting

Quoting is how you tell the shell which expansions to skip. The shell expands a command line before it runs the command, and sometimes that gets in the way:

```bash
echo this is a    test
# this is a test

echo The total is $100.00
# The total is 00.00
```

In the first line, word splitting turns the extra spaces into single word separators. In the second, `$1` is read as a variable. It is empty, so it disappears. Quotes stop both of these.

The shell has three ways to protect text: double quotes, single quotes and the backslash.

### Double Quotes

Inside double quotes, special characters lose their meaning, except for `$`, `\` and `` ` ``. That means:

- word splitting, pathname expansion, tilde expansion and brace expansion are turned off
- parameter expansion, arithmetic expansion and command substitution still work

```bash
echo "this is a    test"        # this is a    test
echo "{a,b} *.txt ~"            # {a,b} *.txt ~
echo "$USER $((2+2)) $(echo hi)"   # user 4 hi
```

Double quotes keep a file name with spaces together as one argument:

```bash
ls -l two words.txt
# ls: cannot access 'two': No such file or directory
# ls: cannot access 'words.txt': No such file or directory

ls -l "two words.txt"
# -rw-r--r-- 1 user user 0 ... two words.txt
```

They also keep line breaks and extra spaces in a variable's value. Without quotes, word splitting turns line breaks into spaces:

```bash
lines=$(printf 'one\ntwo\nthree')
echo $lines      # one two three
echo "$lines"
# one
# two
# three
```

A good habit is to put variables in double quotes, such as `"$file"`, unless you want word splitting.

### Single Quotes

Inside single quotes, nothing is expanded. Every character is taken literally:

```bash
echo '$USER $((2+2)) $(echo hi) {a,b} *.txt ~'
# $USER $((2+2)) $(echo hi) {a,b} *.txt ~
```

The three forms side by side, with one file, `notes.txt`, in the home folder:

```bash
echo text ~/*.txt {a,b} $(echo foo) $((2+2)) $USER
# text /home/user/notes.txt a b foo 4 user

echo "text ~/*.txt {a,b} $(echo foo) $((2+2)) $USER"
# text ~/*.txt {a,b} foo 4 user

echo 'text ~/*.txt {a,b} $(echo foo) $((2+2)) $USER'
# text ~/*.txt {a,b} $(echo foo) $((2+2)) $USER
```

A single quote can't appear inside single quotes, not even with a backslash. Use double quotes, or end the quote, add an escaped `\'` and start a new quote:

```bash
echo "It's fine"      # It's fine
echo 'It'\''s fine'   # It's fine
```

## Escaping Characters

A backslash `\` in front of a character turns off its special meaning, for that one character only. It is useful inside double quotes, to stop a single `$` from expanding:

```bash
echo "The balance for user $USER is: \$5.00"
# The balance for user user is: $5.00
```

It works outside quotes as well, for example for spaces in file names or for a quote character:

```bash
ls -l two\ words.txt     # same as ls -l "two words.txt"
echo It\'s fine          # It's fine
echo "She said \"hi\""   # She said "hi"
```

To get a backslash itself, write `\\`. Inside single quotes, a backslash is just a normal character.

A backslash at the end of a line escapes the line break, so a long command can go over several lines:

```bash
ls -l \
   --reverse \
   --human-readable \
   ~
```

Some commands give a backslash and a letter their own meaning, such as `\n` (new line) and `\t` (tab). This is the command's work, not the shell's. With `echo` you need the `-e` option for it:

```bash
echo -e "a\tb\nc"
# a       b
# c
```
