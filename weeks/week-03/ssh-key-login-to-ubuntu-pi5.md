[← Week 3 - Pipes and text tools notes](week-03-notes.md)

# SSH key login to my Raspberry Pi 5 with a `~/.ssh/config` host alias

From WSL I log in to my Raspberry Pi 5 (Ubuntu 26.10, hostname `ubuntu-pi5`) with `ssh ubuntu-pi5`. I don't type a password, an IP address or a user name. This note shows how it fits together. It is a preview of week 4, exercise 3. See also [Clone from GitHub over SSH in WSL](../week-04/github-ssh-keys-and-multiple-accounts-in-wsl.md), which uses the same `~/.ssh/config` trick for GitHub accounts.

## How it fits together

| Where | File | What it holds |
| --- | --- | --- |
| WSL (client) | `~/.ssh/id_ed25519` | Private key. Never leaves this machine. |
| WSL (client) | `~/.ssh/id_ed25519.pub` | Public key. Safe to share. |
| WSL (client) | `~/.ssh/config` | The `ubuntu-pi5` alias: address, user, which key. |
| WSL (client) | `~/.ssh/known_hosts` | The Pi's host key, saved on the first connection. |
| Pi (server) | `~/.ssh/authorized_keys` | My public key. Lets anyone holding the matching private key log in. |

When I connect, the Pi checks that my client holds the private key matching a line in `authorized_keys`. My client checks that the Pi's host key matches `known_hosts`. Each side proves who it is to the other, and no password is involved.

## 1 - The key pair

I use one ed25519 key, the same one as on Windows. The comment at the end of the public key shows where it was made:

```bash
ssh-keygen -lf ~/.ssh/id_ed25519.pub
# 256 SHA256:CM1PdR30nlxxr016BsFSNcNG4u84iSKve8g5LRfOXm0 bartv@DESKTOP-35EVQ3A (ED25519)
```

To reuse a Windows key in WSL, copy it from `/mnt/c` and tighten the mode. SSH refuses a private key that others can read:

```bash
cp /mnt/c/Users/<you>/.ssh/id_ed25519* ~/.ssh/
chmod 600 ~/.ssh/id_ed25519
```

If you have no key yet, create one instead: `ssh-keygen -t ed25519 -C "you@example.com"`.

## 2 - The public key on the Pi

The Pi's `~/.ssh/authorized_keys` already held this public key, since 12 Oct when I set up the Pi. The folder and file modes matter. With looser modes, sshd ignores the file:

```text
drwx------  ~/.ssh                   (700)
-rw-------  ~/.ssh/authorized_keys   (600)
```

To add a key to a Pi that doesn't have it yet, log in once with the password and run:

```bash
ssh-copy-id -i ~/.ssh/id_ed25519.pub bartvanhoey@192.168.0.194
```

`ssh-copy-id` appends the key to `authorized_keys` and sets the right modes.

## 3 - The host alias in `~/.ssh/config`

```text
Host ubuntu-pi5
      HostName 192.168.0.194
      User bartvanhoey
      IdentityFile ~/.ssh/id_ed25519
      IdentitiesOnly yes
```

```bash
chmod 600 ~/.ssh/config
```

- `Host`: the alias I type. It can be any name.
- `HostName`: the real address. Here it's the Pi's LAN IP.
- `User`: the login name on the Pi, so I don't need `user@`.
- `IdentityFile`: which private key to offer.
- `IdentitiesOnly yes`: offer only that key, not every key in the agent. This prevents `Too many authentication failures` when the agent holds several keys, such as my `id_ed25519_balluno` key.

The alias works with every tool that uses SSH, not just `ssh`:

```bash
ssh ubuntu-pi5
scp notes.txt ubuntu-pi5:~/
rsync -av ./site/ ubuntu-pi5:~/site/
ssh ubuntu-pi5 'uptime'
```

## 4 - Check it

`ssh -G` prints the settings SSH will use for a host, after it applies the config. It doesn't connect:

```bash
ssh -G ubuntu-pi5 | grep -E '^(hostname|user|identityfile|identitiesonly) '
# user bartvanhoey
# hostname 192.168.0.194
# identitiesonly yes
# identityfile ~/.ssh/id_ed25519
```

`BatchMode=yes` turns off password prompts, so this command proves that key login works:

```bash
ssh -o BatchMode=yes ubuntu-pi5 'hostname; uname -m'
# ubuntu-pi5
# aarch64
```

On the very first connection, SSH asks you to trust the Pi's host key. Answer with the full word `yes`. The key goes into `known_hosts`.

## Troubleshooting

- **`Permission denied (publickey)`**: run `ssh -v ubuntu-pi5` and look for `Offering public key`. If the right key is offered but refused, check `authorized_keys` and the modes of `~/.ssh` on the Pi.
- **`Bad owner or permissions on ~/.ssh/config`**: run `chmod 600 ~/.ssh/config`.
- **`REMOTE HOST IDENTIFICATION HAS CHANGED`** after reflashing the Pi: the Pi has a new host key. Remove the old entry with `ssh-keygen -R 192.168.0.194` and connect again.
- **The connection hangs or times out**: the Pi's IP may have changed, because DHCP hands out addresses. Give the Pi a fixed address in the router (a DHCP reservation) so `HostName` stays correct.
- **`E325: ATTENTION` when you open `~/.ssh/config` in vim**: a `.config.swp` file is left over from an earlier vim session. Close the other vim, or delete the `.swp` file if no vim is open.

## Next steps (weeks 9 and 14)

- Turn off password login on the Pi: `PasswordAuthentication no` in a file under `/etc/ssh/sshd_config.d/`, then `sudo systemctl reload ssh`. Do this only after key login works.
- Add a passphrase to the key, and use `ssh-agent` so you type it only once per session.
