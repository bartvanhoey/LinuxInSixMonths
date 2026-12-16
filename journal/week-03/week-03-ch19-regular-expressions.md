[← Week 3 notes](week-03-journal.md)

# Week 3 notes - Chapter 19: Regular Expressions

A regular expression (regex) is a small pattern language for describing text. You write a pattern, and a tool finds every piece of text that matches it. You can describe a whole family of strings at once, such as "any line that starts with a number", instead of searching for one fixed word. On Linux you mostly use regexes with `grep`, `sed`, `awk`, `less` and `vim`.

## grep

`grep` prints every line of its input that matches a pattern. Wrap the pattern in single quotes, so the shell passes it to `grep` as it is instead of expanding it first.

```bash
grep 'error' log.txt              # lines that contain "error"
grep -E 'error|warning' log.txt   # either word (-E turns on extended regexes)
grep -v '^#' config.conf          # lines that are not comments (-v inverts the match)
```

A good way to learn is to run `grep --color=auto -E 'pattern' file`, which highlights exactly what matched. Then change the pattern a little and watch how the highlighting changes.

## Metacharacters and Literals

Most characters in a pattern are literals: they match themselves, so `cat` matches **cat** and con**cat**enate. A few are metacharacters with a special meaning: `^ $ . [ ] { } - ? * + ( ) |` and `\`.

To match a metacharacter literally, escape it with a backslash: `\.` matches a real dot.

Regexes are not shell globs. In the shell, `*.txt` means "any filename ending in .txt". In a regex, `*` repeats whatever comes before it, and `.` matches any character. The regex version of that pattern is `.*\.txt$`.

## The Any Character

`.` matches any single character. For example, `c.t` matches cat, cot and c9t.

## Anchors

`^` matches the start of a line and `$` matches the end of a line.

```bash
grep '^root' /etc/passwd   # lines that begin with "root"
grep 'bash$' /etc/passwd   # lines that end with "bash"
grep -v '^$' file          # drop empty lines
```

## Bracket Expressions and Character Classes

`[abc]` matches one character from the set. For example, `gr[ae]y` matches gray and grey.

### Negation

`[^abc]` matches one character that is **not** in the set. For example, `[^0-9]` matches any non-digit. The `^` only negates when it is the first character inside the brackets.

### Traditional Character Ranges

`[a-z]` matches one character in a range. For example, `[0-9]+` matches 42 and 2026.

### POSIX Character Classes

## POSIX Basic vs. Extended Regular Expressions

Linux tools come with two dialects:

- **Basic (BRE)** is the default for `grep` and `sed`. In basic mode, `+ ? | ( ) { }` count as literal characters unless you put a backslash in front of them.
- **Extended (ERE)** is what you get with `grep -E` or `sed -E`. Those characters work as operators without backslashes. This is easier to read, so most people use `-E`.

```bash
grep 'ab\+c' file     # BRE: needs a backslash
grep -E 'ab+c' file   # ERE: cleaner
```

Online testers such as regex101.com explain a pattern piece by piece, but they default to PCRE (Perl-compatible regexes), which is slightly different from what `grep -E` uses.

## Alternation

`a|b` matches either a or b (extended). For example, `cat|dog` matches cat or dog. Use parentheses to group: `(ab)+` matches ab and abab, and `\.(jpg|png)$` matches a name that ends in .jpg or .png.

## Quantifiers

A quantifier says how many times the element before it may appear.

| Pattern | Meaning | Example | Matches |
| --- | --- | --- | --- |
| `?` | 0 or 1 (extended) | `colou?r` | color, colour |
| `*` | 0 or more | `ab*c` | ac, abc, abbbc |
| `+` | 1 or more (extended) | `ab+c` | abc, abbc (but not ac) |
| `{n,m}` | between n and m repeats (extended) | `[0-9]{3}` | exactly three digits |

### `?` - Match an Element Zero or One Time

`colou?r` matches both color and colour: the `u` may appear once or not at all.

### `*` - Match an Element Zero or More Times

`ab*c` matches ac, abc and abbbc. Combined with the any character, `.*` means "anything, or nothing".

### `+` - Match an Element One or More Times

`ab+c` matches abc and abbc, but not ac: the `b` must appear at least once.

### `{ }` - Match an Element a Specific Number of Times

`{n}` means exactly n times, `{n,m}` between n and m times, `{n,}` n or more times and `{,m}` at most m times. For example, `[0-9]{3}` matches exactly three digits.

## Putting Regular Expressions to Work

```bash
grep '^#' config.conf             # comment lines
grep -v '^\s*$' file              # drop empty and whitespace-only lines
grep -E '^[0-9]{3}-[0-9]{4}$' f   # lines like 555-1234
grep -E 'error|warning' log.txt   # either word
grep -Eo '[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+' log   # pull out IPv4-looking addresses (-o prints only the match)
sed -E 's/[0-9]+/N/g' file        # replace every number with N
ls | grep -E '\.(jpg|png)$'       # image files
```
