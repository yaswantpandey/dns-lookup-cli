"""Resolve a single hostname or reverse-lookup a single IP with the system resolver."""
import argparse
import ipaddress
import json
import socket


def lookup(name, family="any"):
    families = {"any": socket.AF_UNSPEC, "4": socket.AF_INET, "6": socket.AF_INET6}
    if not name or any(c.isspace() or c in "/:\\@" for c in name):
        raise ValueError("Enter a hostname, without a scheme or path.")
    results = socket.getaddrinfo(name, None, families[family], socket.SOCK_STREAM)
    return sorted({item[4][0] for item in results})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?", default="localhost")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--family", choices=["any", "4", "6"], default="any")
    mode.add_argument("--reverse", action="store_true", help="Supply an IP address instead of a name")
    args = parser.parse_args()
    if args.reverse:
        result = socket.gethostbyaddr(str(ipaddress.ip_address(args.name)))[0]
    else:
        result = lookup(args.name, args.family)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}") from None
    except (EOFError, KeyboardInterrupt):
        raise SystemExit("Cancelled.") from None
