# Week 02 - Exercises

## Exercise 1: layout tour (`/etc`)

```bash
# List the first 10 entries in the /etc directory.
ls /etc | head -10

# head /etc/passwd displays the first 10 lines of /etc/passwd, a system file containing basic account information, such as usernames and assigned user IDs.
head /etc/passwd

# `head -n 20 /etc/passwd` would instead show the first 20 lines.
head -n 20 /etc/passwd

# Count all .conf files under /etc, ignoring permission errors
find /etc -name "*.conf" 2>/dev/null | wc -l

# Count all .conf files under /etc, ignoring permission errors, and show the first 10 matches
find /etc -name "*.conf" 2>/dev/null | head -n 10
```

## Exercise 2: tricky file names

```bash
# Read the content of the file called -
cat < -

# Read the content of the file called --spaces in this filename--
cat < --spaces in this filename--
# => -bash: --spaces: No such file or directory
# Without quotes the shell splits the name at the spaces, so it redirects from "--spaces" only.

cat < '--spaces in this filename--'

# Read the content of a hidden file called ...hidden-file
cat < ...hidden-file
```

## Exercise 2: `ls` in depth

```bash
# List all files in the current directory, including hidden files, and show their inode numbers
ls -lai

# List all files in the current directory, including hidden files, and show their inode numbers, sorted by inode number
ls -lai | sort -n

# List both the user's home directory (symbolized by the “~” character) and the /usr directory:
ls ~ /usr

# List entries in the current directory as a detailed, time-sorted list, from oldest to newest.
ls -lt --reverse

# Counts the number of entries displayed in /usr/bin.
ls /usr/bin | wc -l

# Display details in long format for entries in three system directories
ls -l /bin /lib /sbin

# List all files in the user's home directory, including hidden files, in long format
ls -la ~

# List the details of the /tmp directory itself, not its contents
ls -ld /tmp

```

## Exercise 2: `du` (disk usage) in depth

```bash
# du stands for disk usage. It reports how much disk space files and directories take up, and it walks the directory tree recursively.

# Show the disk usage of ~/src directory inside the user's home directory, in human-readable format (e.g., KB, MB, GB):
du -sh ~/src

# sizes of everything in /var, hiding permission errors
du -sh /var/* 2>/dev/null

# 10 biggest files and directories under here
du -ah | sort -rh | head

```

## Exercise 2: `df` (disk free) in depth

```bash
# df stands for disk free. It reports free and used space per mounted filesystem, not per directory like du.

# Show all mounted filesystems with sizes in human-readable format (e.g., KB, MB, GB)
df -h

# Same, and also show the filesystem type (in WSL the Windows drives appear as 9p or drvfs)
df -hT
```

## Exercise 2: `find` in depth

```bash
# Find all files in the current directory & subdirectories exactly 1033 bytes and not executable
find . -type f -size 1033c ! -executable

# Same search, and show the file type of each match (to check which one is human-readable text)
find . -type f -size 1033c ! -executable -exec file {} +

# Same search, and display the contents of each match
find . -type f -size 1033c ! -executable -exec cat {} +

# Same search, display the contents with all spaces and newlines removed, then end with one newline
find . -type f -size 1033c ! -executable -exec cat {} + | tr -d ' \n';  echo

```

## Extra `find` drills

Try each task yourself first; the solutions are at the end of this exercise.

### Setup: a sandbox to search

Run this once. It builds a small fake .NET repo in `/tmp/find-lab` with varied names, sizes, ages, permissions, links and empty directories.

```bash
rm -rf /tmp/find-lab && mkdir -p /tmp/find-lab && cd /tmp/find-lab

mkdir -p src/App/bin/Debug src/App/obj src/Lib/bin src/Lib/Models docs/images empty-dir/nested-empty .git/hooks
echo 'class Program {}'        > src/App/Program.cs
echo 'class Startup {}'        > src/App/Startup.cs
echo 'class User {}'           > src/Lib/Models/User.cs
echo 'class ORDER {}'          > src/Lib/Models/ORDER.CS
echo '<Project/>'              > src/App/App.csproj
echo '<Project/>'              > src/Lib/Lib.csproj
echo 'dll'                     > src/App/bin/Debug/App.dll
echo 'cs in bin'               > src/App/bin/Debug/Generated.cs
echo 'cs in bin'               > src/Lib/bin/Lib.cs
echo 'readme'                  > README.md
echo 'readme'                  > docs/readme.md
echo '#!/bin/bash'             > build.sh && chmod 755 build.sh
echo 'secret'                  > secret.txt && chmod 600 secret.txt
echo 'open'                    > open.txt   && chmod 666 open.txt

# size: 5 MB, 20 MB and a 2 KB file
head -c 5M  /dev/urandom > docs/images/small.bin
head -c 20M /dev/urandom > docs/images/big.bin
head -c 2K  /dev/urandom > docs/images/tiny.bin

# links
ln -s src/App/Program.cs link-to-program
ln -s does-not-exist.txt dangling-link

# age: one file 10 days old, one 2 hours old, one 5 minutes old
touch -d '10 days ago'    old.log
touch -d '2 hours ago'    recent.log
touch -d '5 minutes ago'  fresh.log

cd /tmp/find-lab

# Check it worked: How many entries are in /tmp/find-lab.
 `find /tmp/find-lab | wc -l`
# should print a number above 30.
```

```bash

### Part A: name and type
# A1. List every `.cs` file (case-sensitive). How many do you get?
find . -name "*.cs"
# A2. Repeat A1 but also match `ORDER.CS`. What changed, and which flag did it?
find . -iname "*.cs"
# A3. List only directories. Then only symlinks. Then only regular files.
find . -type d
find . -type l
find . -type f
# A4. List the files whose name starts with `read` (any case).
find . -iname "read*"
# A5. Find files that are **not** `.cs` files (`!` or `-not`).
find . -type f -not -iname "*.cs"
# A6. Find `.cs` **or** `.csproj` files in one command (`-o`, with escaped parentheses).
find . \( -name "*.cs" -o -name "*.csproj" \)
# A7. Search only the top two levels (`-maxdepth 2`), then only files at least three levels deep (`-mindepth 3`).
find . -maxdepth 2
find . -mindepth 3 -type f

### Part B: size and time
# B1. Find files larger than 10 MB.
find . -type f -size +10M
# B2. Find files between 1 MB and 10 MB (hint: combine `-size +1M` and `-size -10M`).
find . -type f -size +1M -size -10M
# B3. Find files smaller than 100 bytes that are not empty (`-size -100c`, `-not -empty`).
find . -type f -size -100c -not -empty
# B4. Find files modified in the last 24 hours (`-mtime -1`), then in the last 30 minutes (`-mmin -30`).
find . -type f -mtime -1
find . -type f -mmin -30
# B5. Find files **older** than 7 days (`-mtime +7`).
find . -type f -mtime +7
# B6. Explain why `-mtime +7` does not match a file that is exactly 7.5 days old. (Look up how `find` rounds days.)
find counts whole 24h periods and rounds the age DOWN, so 7.5 days counts as 7, and "+7" means "more than 7", i.e. 8 or more. Use -mmin for exact limits.
# B7. Show size and date for every match (`-printf '%s bytes  %TY-%Tm-%Td  %p\n'`).
find . -type f -printf '%s bytes  %TY-%Tm-%Td  %p\n'

### Part C: owner and permissions
# C1. Find files owned by you (`-user "$USER"`). Then files **not** owned by you.
find . -user "$USER"
find . -not -user "$USER"
# C2. Find files with exactly mode 600 (`-perm 600`).
find . -type f -perm 600
# C3. Find files that are executable by the owner (`-perm -u+x`).
find . -type f -perm -u+x
# C4. Find files that anyone can write to (`-perm -o+w`).
find . -type f -perm -o+w
# C5. Explain the difference between `-perm 644`, `-perm -644` and `-perm /644`.
explain the difference between `-perm 644`, `-perm -644` and `-perm /644`.
# 644   = exactly these bits and nothing else
# -644  = ALL of these bits set (others may also be set)
# /644  = ANY of these bits set
# C6. Find files in `/etc` that are readable by nobody except root: `-perm 600 -user root`. Hide errors.
find ./etc -type f -perm 600 -user root 2>/dev/null

### Part D: actions
# D1. Print a detailed listing of each `.csproj` file with `-ls`.
find . -name "*.csproj" -ls
# D2. Run `wc -l` on every `.cs` file with `-exec ... {} \;`. Count how many times `wc` is started. Count the total number of lines in all `.cs` per file
find . -name "*.cs" -exec wc -l {} \;
# D3. Do the same with `-exec ... {} +`. What is different in the output and in the number of `wc` runs? => it adds a total line at the end, and runs `wc` fewer times.
find . -name "*.cs" -exec wc -l {} +
# D4. Use `-exec grep -l "class" {} +` to list files that contain the word `class`.
find . -type f -exec grep -l "class" {} +
# D5. Delete the `.log` files in two steps: first list them, then add `-delete`. Why must `-delete` come **last**?
find . -name "*.log"
find . -name "*.log" -delete
# D6. Use `-ok rm {} \;` on `open.txt` to see the confirmation prompt. Answer `n`.
find . -name open.txt -ok rm {} \;
# D7. Handle odd file names safely: `find . -print0 | xargs -0 ls -ld`. Why is `-print0` needed?
find . -print0 | xargs -0 ls -ld

### Part E: pruning

# E1. Find all `.cs` files, **including** the ones in `bin` (baseline). Count them.
find . -name "*.cs" | wc -l
# E2. Find all `.cs` files, skipping every `bin` directory with `-prune`. Count again.
find . -name bin -prune -o -name "*.cs" -print | wc -l
# E3. Skip both `bin` and `obj` (`\( -name bin -o -name obj \) -prune -o ... -print`).
find . \( -name bin -o -name obj \) -prune -o -name "*.cs" -print
# E4. Skip `.git` and list the rest of the tree. Why is `-print` needed at the end?
find . -name .git -prune -o -print
# E5. Explain why `find . -name bin -prune -o -name "*.cs"` without `-print` still prints the `bin` directories.
with no action, find adds an implicit -print around the WHOLE expression:
( -name bin -prune -o -name "*.cs" ) -print, so the pruned bin directory itself is printed too.

### Part F: hiding errors
# F1. Run `find / -name "*.conf" | head -3`. Note the "Permission denied" lines.
find / -name "*.conf" | head -3
# F2. Run it again with `2>/dev/null`.
find / -name "*.conf" 2>/dev/null | head -3
# F3. Put `2>/dev/null` in the middle of the command (before the pipe or before the path). What happens? Explain why redirections belong at the end of the command they apply to.
=> redirections belong at the end of the command they apply to. `2>/dev/null` only redirects stderr of the command it is attached to. After the pipe it would belong to `head`, not to `find`, so the errors would still appear.
# F4. Count the errors instead of hiding them: `find / -name "*.conf" 2>&1 >/dev/null | wc -l`. Explain the order of `2>&1` and `>/dev/null`.

### Part G: challenges on your real projects
# G1. The 10 largest files (biggest first as `<size in bytes> <path>`) under `~/src`, with sizes (use `-type f`, `-printf` or `-exec du`, then `sort -rh | head`).
find ~/src -type f -printf '%s %p\n' 2>/dev/null | sort -rn | head -10
# explanation
# => `find ~/src -type f` walks `~/src` and keeps regular files only (no directories or symlinks).# => `-printf '%s %p\n'` prints each match as its size in bytes (`%s`), a space, its path (`%p`) and a newline (`\n`) instead of just the path.
# => `2>/dev/null` hides errors such as "Permission denied" (stderr only); it applies to `find`, so it sits right after it, before the pipe.
# => `sort -rn` sorts numerically (`-n`) in reverse (`-r`), so the largest size is first. Plain `sort` would compare as text and put `9` after `10`.
# => `head -10` keeps only the first 10 lines.

# G2. All `.csproj` files modified this week, ignoring `bin` and `obj`.
find ~/src \( -name bin -o -name obj \) -prune -o -name "*.csproj" -mtime -7 -print
# G3. All empty directories in this repo (`-type d -empty`), and all empty files.
find . -type d -empty
find . -type f -empty
# G4. All `bin` and `obj` directories under `~/src` and their total size (hint: `-type d \( -name bin -o -name obj \) -prune`, then `du -shc`). Do not delete them.
find ~/src -type d \( -name bin -o -name obj \) -prune -print0 | du -shc --files0-from=-
# G5. Every file in `~/src` containing the text `TODO`, using `find` + `grep` (then compare with `grep -r --include=*.cs TODO ~/src`).
find ~/src -type f -name "*.cs" -exec grep -l "TODO" {} +
# G6. Find duplicate-sized files in `docs/images`, sorted by size (`-printf '%s %p\n' | sort -n`).
find docs/images -type f -printf '%s %p\n' | sort -n
```
