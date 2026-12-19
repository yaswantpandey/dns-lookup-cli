# DNS Lookup CLI

Resolve a hostname to IPv4 or IPv6 addresses or perform a reverse lookup through the system resolver.

## Quick start

Use Python 3.12 or later. This project uses only the Python standard library. These examples use the Windows Python launcher. On Linux and macOS, replace `py` with `python3`.

```powershell
git clone https://github.com/yaswantpandey/dns-lookup-cli.git
cd dns-lookup-cli
py main.py localhost
py main.py localhost --family 4
py main.py 127.0.0.1 --reverse
```

The first command returns deduplicated addresses for the local host. Use `--family 4` or `--family 6` to filter by address family. Reverse mode accepts a single IP address.

## Working with the results

Results depend on the hosts file, system DNS configuration and network availability. External names can trigger network requests. A reverse lookup may have no record.

## Tests

Run the tests from the repository root.

```powershell
py -B -m unittest discover -v
```
