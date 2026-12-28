BACKUP

Setup

Set the same long random BACKUP_TOKEN on both computers.
On the laptop, set BACKUP_URL=http://<second-pc-ip>:9091/backup.
On a new system, run python remote.py pull before server.py.

Use this only on your home network or a VPN, because plain HTTP isn't encrypted.
