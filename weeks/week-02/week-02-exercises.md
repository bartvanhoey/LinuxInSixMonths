# Week 02 - Exercises

Try each task yourself first; the solutions are in [week-02-solutions.md](week-02-solutions.md).

## Exercise 1: layout tour (`/etc`)

```bash
# List the first 10 entries in the /etc directory.

# Show the first 10 lines of /etc/passwd, a system file containing basic account information, such as usernames and assigned user IDs.

# Show the first 20 lines of /etc/passwd instead.

# Count all .conf files under /etc, ignoring permission errors

# Count all .conf files under /etc, ignoring permission errors, and show the first 10 matches

```

## Exercise 2: tricky file names

```bash
# Read the content of the file called -

# Read the content of the file called --spaces in this filename--
# What happens without quotes, and why?

# Read the content of a hidden file called ...hidden-file

# Read the content of the only human-readable file in the folder my-files, ignoring the other files that are binary or empty

# in one line, find the only human-readable file in the folder my-files and display its content, ignoring the other files that are binary or empty

```

## Exercise 3: `ls` in depth

```bash
# List all files in the current directory, including hidden files, and show their inode numbers

# List all files in the current directory, including hidden files, and show their inode numbers, sorted by inode number

# List both the user's home directory (symbolized by the “~” character) and the /usr directory:

# List entries in the current directory as a detailed, time-sorted list, from oldest to newest.

# Counts the number of entries displayed in /usr/bin.

# Display details in long format for entries in three system directories

# List all files in the user's home directory, including hidden files, in long format

# List the details of the /tmp directory itself, not its contents

```

## Exercise 4: `du` (disk usage) in depth

```bash
# du stands for disk usage. It reports how much disk space files and directories take up, and it walks the directory tree recursively.

# Show the disk usage of ~/src directory inside the user's home directory, in human-readable format (e.g., KB, MB, GB):

# sizes of everything in /var, hiding permission errors

# 10 biggest files and directories under here

```

## Exercise 5: `df` (disk free) in depth

```bash
# df stands for disk free. It reports free and used space per mounted filesystem, not per directory like du.

# Show all mounted filesystems with sizes in human-readable format (e.g., KB, MB, GB)

# Same, and also show the filesystem type (in WSL the Windows drives appear as 9p or drvfs)

```

## Exercise 6: `find` in depth

```bash
# Find all files in the current directory & subdirectories exactly 1033 bytes and not executable

# Same search, and show the file type of each match (to check which one is human-readable text)

# Same search, and display the contents of each match

# Same search, display the contents with all spaces and newlines removed, then end with one newline

# find all files in the entire filesystem owned by alice, in group devs, and exactly 33 bytes in size, ignoring permission errors

# Same search, and display the contents of each match

```

## Extra `find` drills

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

### Part A: name and type

```bash
# A1. List every `.cs` file (case-sensitive). How many do you get?

# A2. Repeat A1 but also match `ORDER.CS`. What changed, and which flag did it?

# A3. List only directories. Then only symlinks. Then only regular files.

# A4. List the files whose name starts with `read` (any case).

# A5. Find files that are **not** `.cs` files (`!` or `-not`).

# A6. Find `.cs` **or** `.csproj` files in one command (`-o`, with escaped parentheses).

# A7. Search only the top two levels (`-maxdepth 2`), then only files at least three levels deep (`-mindepth 3`).

```

### Part B: size and time

```bash
# B1. Find files larger than 10 MB.

# B2. Find files between 1 MB and 10 MB (hint: combine `-size +1M` and `-size -10M`).

# B3. Find files smaller than 100 bytes that are not empty (`-size -100c`, `-not -empty`).

# B4. Find files modified in the last 24 hours (`-mtime -1`), then in the last 30 minutes (`-mmin -30`).

# B5. Find files **older** than 7 days (`-mtime +7`).

# B6. Explain why `-mtime +7` does not match a file that is exactly 7.5 days old. (Look up how `find` rounds days.)

# B7. Show size and date for every match (`-printf '%s bytes  %TY-%Tm-%Td  %p\n'`).

```

### Part C: owner and permissions

```bash
# C1. Find files owned by you (`-user "$USER"`). Then files **not** owned by you.

# C2. Find files with exactly mode 600 (`-perm 600`).

# C3. Find files that are executable by the owner (`-perm -u+x`).

# C4. Find files that anyone can write to (`-perm -o+w`).

# C5. Explain the difference between `-perm 644`, `-perm -644` and `-perm /644`.

# C6. Find files in `/etc` that are readable by nobody except root: `-perm 600 -user root`. Hide errors.

```

### Part D: actions

```bash
# D1. Print a detailed listing of each `.csproj` file with `-ls`.

# D2. Run `wc -l` on every `.cs` file with `-exec ... {} \;`. Count how many times `wc` is started. Count the total number of lines in all `.cs` per file

# D3. Do the same with `-exec ... {} +`. What is different in the output and in the number of `wc` runs?

# D4. Use `-exec grep -l "class" {} +` to list files that contain the word `class`.

# D5. Delete the `.log` files in two steps: first list them, then add `-delete`. Why must `-delete` come **last**?

# D6. Use `-ok rm {} \;` on `open.txt` to see the confirmation prompt. Answer `n`.

# D7. Handle odd file names safely: `find . -print0 | xargs -0 ls -ld`. Why is `-print0` needed?

```

### Part E: pruning

```bash
# E1. Find all `.cs` files, **including** the ones in `bin` (baseline). Count them.

# E2. Find all `.cs` files, skipping every `bin` directory with `-prune`. Count again.

# E3. Skip both `bin` and `obj` (`\( -name bin -o -name obj \) -prune -o ... -print`).

# E4. Skip `.git` and list the rest of the tree. Why is `-print` needed at the end?

# E5. Explain why `find . -name bin -prune -o -name "*.cs"` without `-print` still prints the `bin` directories.

```

### Part F: hiding errors

```bash
# F1. Run `find / -name "*.conf" | head -3`. Note the "Permission denied" lines.

# F2. Run it again with `2>/dev/null`.

# F3. Put `2>/dev/null` in the middle of the command (before the pipe or before the path). What happens? Explain why redirections belong at the end of the command they apply to.

# F4. Count the errors instead of hiding them: `find / -name "*.conf" 2>&1 >/dev/null | wc -l`. Explain the order of `2>&1` and `>/dev/null`.

```

### Part G: challenges on your real projects

```bash
# G1. The 10 largest files (biggest first as `<size in bytes> <path>`) under `~/src`, with sizes (use `-type f`, `-printf` or `-exec du`, then `sort -rh | head`).

# G2. All `.csproj` files modified this week, ignoring `bin` and `obj`.

# G3. All empty directories in this repo (`-type d -empty`), and all empty files.

# G4. All `bin` and `obj` directories under `~/src` and their total size (hint: `-type d \( -name bin -o -name obj \) -prune`, then `du -shc`). Do not delete them.

# G5. Every file in `~/src` containing the text `TODO`, using `find` + `grep` (then compare with `grep -r --include=*.cs TODO ~/src`).

# G6. Find duplicate-sized files in `docs/images`, sorted by size (`-printf '%s %p\n' | sort -n`).

```

## Exercise 7: following logs with `tail -f`

Parts A to F use a fake log writer, so you can drill the commands without .NET. Parts G and H use a real ASP.NET Core app.

### Setup A: a fake log writer

```bash
mkdir -p ~/tmp/tail-lab && cd ~/tmp/tail-lab
: > app.log

# Writes one line per second in the background: a mix of INFO, WARN and ERROR
(
  i=0
  while true; do
    i=$((i+1))
    case $((i % 5)) in
      0) level=ERROR ;;
      1|3) level=WARN ;;
      *) level=INFO ;;
    esac
    echo "$(date +%T) $level request $i path=/api/items/$((RANDOM % 20))" >> app.log
    sleep 1
  done
) &
echo "writer PID: $!"
```

Stop it when you are done with Parts A to F: `kill <PID>` (or `kill %1`).

### Part A: the basics

```bash
# A1. Show the last 10 lines of `app.log`, then the last 3. What is the default?

# A2. Follow the file live with `tail -f`. Stop with Ctrl-C. Does Ctrl-C stop the writer too? Why not?

# A3. Follow the file but start with the last 20 lines (`tail -n 20 -f`).

# A4. Show everything from line 5 onwards (`tail -n +5`), no following.

# A5. Follow only new lines, with no history (`tail -n 0 -f`).

# A6. Follow two files at once (`tail -f app.log /etc/hostname`). What does tail print between files?

# A7. Compare `head -n 3`, `tail -n 3` and `sed -n '4,6p'` on the same file.

```

### Part B: filtering a live stream with `grep`

```bash
# B1. Follow only the ERROR lines: `tail -f app.log | grep ERROR`.

# B2. Follow ERROR **or** WARN lines (`grep -E`).

# B3. Follow everything except INFO (`grep -v`).

# B4. Add a second filter after the first: `tail -f app.log | grep ERROR | grep 'items/1'`. Does it print anything quickly? Why does it feel stuck?

# B5. Fix B4 use `grep --line-buffered` on the first grep to flush every line immediately.

# B6. Highlight instead of filter: `tail -f app.log | grep --color=always -E 'ERROR|$'` (the empty `$` alternative keeps every line).

# B7. Search a file for the word "millionth" (case-insensitive) and show the matching lines with line numbers.

# B8. Show only the word after "millionth" in the matching lines (hint: `awk`).

```

### Part C: when the file changes underneath you

```bash
# C1. Terminal 1: `tail -f app.log`. Terminal 2: `: > app.log` (truncate). Note the message `tail` prints and what happens to the following.

# C2. Terminal 1: `tail -f app.log`. Terminal 2: `mv app.log app.log.1 && touch app.log`. Does `tail -f` follow the new file? Which one does it show?

# C3. Repeat C2 with `tail -F app.log`. What changed, and what do the extra messages say?

# C4. Delete the file while `tail -f` runs (`rm app.log`). The writer is still running and recreates the file with `>>`. Does `tail -f` see the new file? Does `tail -F`?

```

### Part D: `less +F`

```bash
# D1. Run `less +F app.log`. Compare with `tail -f`.

# D2. Press Ctrl-C to stop following, scroll up with the arrow keys and search with `/ERROR`.

# D3. Press `F` to resume following, then `q` to quit.

# D4. When is `less +F` better than `tail -f`? When is it worse?

```

### Part E: stdout, stderr and redirection

```bash
# E1. Run `( echo "to stdout"; echo "to stderr" >&2 ) > out.log` and note what ends up in the file and what on your screen.

# E2. Redirect both streams into one file: `> out.log 2>&1`. Then swap the order: `2>&1 > out.log`. What differs?

# E3. Append instead of overwrite (`>>`). Why do you want `>>` for a log you are following with `tail -f`?

# E4. Send the same output to the screen **and** a file with `tee`: `command 2>&1 | tee out.log`.

# E5. Run `ls /nonexistent /tmp > both.log 2>&1` and read `both.log`. Where does the error line appear?

```

### Part F: the log as a tool

```bash
# F1. Count the lines per level with `awk '{print $2}' app.log | sort | uniq -c`. What does each step do?

# F2. Show the last 5 ERROR lines.

# F3. Count the requests per second with `cut -c1-8 app.log | uniq -c | tail`.

# F4. Follow the file and count the ERROR lines so far with a watcher in a second terminal (`watch -n 1 'grep -c ERROR ~/tmp/tail-lab/app.log'`).

# F5. Use `tail -f app.log | head -n 5`. Why does `tail` exit by itself after 5 lines?

```

### Setup B: a real ASP.NET Core app

Run this once. It creates a minimal web API and adds one log line of our own.

```bash
cd ~/src
dotnet new webapi -o tail-demo --no-https
cd tail-demo
```

Open `Program.cs` and add this line above `app.Run();`:

```csharp
app.MapGet("/hello/{name}", (string name, ILogger<Program> logger) =>
{
    logger.LogInformation("Hello requested for {Name}", name);
    return $"Hello {name}";
});
```

Run it so that it writes to a log file. The port is fixed, so you can use the same `curl` commands:

```bash
# Terminal 1:
dotnet run --no-launch-profile -- --urls http://localhost:5099 \
  --Logging:LogLevel:Microsoft.AspNetCore=Information > /tmp/app.log 2>&1
```

The command line after `--` is passed to the app. The second option turns on request logging, which is hidden by default.

### Part G: follow the real app

```bash
# G1. Terminal 2: `tail -f /tmp/app.log`. Terminal 3: `curl -i localhost:5099/weatherforecast`. What lines appear in terminal 2?

# G2. `curl -i localhost:5099/nothing-here`. Which status code and which log line do you see?

# G3. `curl localhost:5099/hello/Linux`. Find your own `Hello requested for Linux` line in the log.

# G4. Follow the log and print only lines with `Hello` or a 404 (`grep --line-buffered -E 'Hello|404'`).

# G5. Send 20 requests in a loop (`for i in $(seq 1 20); do curl -s localhost:5099/hello/user$i > /dev/null; done`) and watch the log scroll.

# G6. Find the line with `Now listening on:` using `grep -n`.

# G7. Stop the app (Ctrl-C in terminal 1). What does the last part of the log say about shutdown?

# G8. Run it **without** `> /tmp/app.log 2>&1`. Where does the output go, and why can't you follow it from another terminal?

# G9. Run it again with only `> /tmp/app.log` (no `2>&1`) and trigger an unhandled error, for example by starting a second copy on the same port. Which output went to the file and which stayed on your screen? Explain what this means for production logs.

```

### Part H: the file is gone, but the process is not

Run the app with `> /tmp/app.log 2>&1` again, then:

```bash
# H1. Find the app's PID: `pgrep -f tail-demo` (note: there may be two entries, `dotnet run` and the app itself).

# H2. `ls -l /proc/<pid>/fd`. Which descriptors are 0, 1 and 2, and where do 1 and 2 point?

# H3. `rm /tmp/app.log` while the app is running. Send a few requests. Does the app still work?

# H4. `ls -l /proc/<pid>/fd` again. What does the `(deleted)` suffix mean?

# H5. Read the "deleted" log back with `cat /proc/<pid>/fd/1`. Why does this work?

# H6. Does `df` show the space as free? Why is a big log that was deleted while the process is running a classic reason for a full disk?

# H7. Recover: restart the app with `> /tmp/app.log 2>&1`, or truncate instead of deleting (`: > /tmp/app.log`). Which is safe to do on a running process?

```

Clean up when you are finished:

```bash
kill %1 2>/dev/null      # the fake writer, if it is still running in this shell
rm -rf ~/tmp/tail-lab /tmp/app.log
```
