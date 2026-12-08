"""CYB 333: rate-limited TCP scanner for ONLY permitted classroom targets."""

import argparse
import socket
import time
from datetime import datetime

# Explicitly restricted to the two targets allowed in the assignment.
ALLOWED_HOSTS = {"localhost", "127.0.0.1", "scanme.nmap.org"}
COMMON_PORTS = (21, 22, 80, 443)
TIMEOUT_SECONDS = 0.75
DELAY_SECONDS = 0.20
MAX_PORTS = 100  # Avoid overly broad scans, particularly on the public test host.


def validate_host(host: str) -> str:
    """Allow only instructor-approved hostnames and verify they resolve."""
    if host.lower() not in ALLOWED_HOSTS:
        raise ValueError("Host not authorized. Use 127.0.0.1, localhost, or scanme.nmap.org.")
    try:
        return socket.gethostbyname(host)
    except socket.gaierror as error:
        raise ValueError(f"Cannot resolve host {host}: {error}") from error


def validate_ports(start: int, end: int) -> range:
    """Reject invalid values and large ranges before making connections."""
    if not (1 <= start <= 65535 and 1 <= end <= 65535):
        raise ValueError("Port numbers must be between 1 and 65535.")
    if start > end:
        raise ValueError("Start port cannot be greater than end port.")
    if end - start + 1 > MAX_PORTS:
        raise ValueError(f"For safety, scan a maximum of {MAX_PORTS} ports per run.")
    return range(start, end + 1)


def probe_port(ip: str, port: int) -> str:
    """Check a TCP port with a timeout; always close the socket afterward."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(TIMEOUT_SECONDS)
            status = sock.connect_ex((ip, port))
            if status == 0:
                return "OPEN"
            # Timeout/filtered behavior may differ across operating systems.
            if status in (10060, 110, 60):
                return "TIMEOUT / FILTERED"
            return "CLOSED / UNREACHABLE"
    except (OSError, socket.timeout) as error:
        return f"ERROR: {error}"


def scan(host: str, ports: list[int]) -> None:
    """Print individual results and a summary with timestamps and elapsed time."""
    ip = validate_host(host)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{stamp}] Authorized scan: {host} ({ip})")
    print(f"Ports: {ports} | timeout={TIMEOUT_SECONDS}s | delay={DELAY_SECONDS}s")
    start_time = time.monotonic()
    open_ports = []
    for number, port in enumerate(ports):
        result = probe_port(ip, port)
        if result == "OPEN":
            open_ports.append(port)
        print(f"Port {port:>5}: {result}")
        if number < len(ports) - 1:
            time.sleep(DELAY_SECONDS)
    print(f"Open ports: {open_ports if open_ports else 'none found'}")
    print(f"Total ports checked: {len(ports)}")
    print(f"Elapsed seconds: {time.monotonic() - start_time:.2f}")
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Scan complete")


def main() -> None:
    parser = argparse.ArgumentParser(description="Safe classroom port scanner (approved targets only)")
    parser.add_argument("--host", default="127.0.0.1", help="localhost or scanme.nmap.org only")
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--common", action="store_true", help="scan ports 21, 22, 80, 443")
    selection.add_argument("--range", nargs=2, type=int, metavar=("START", "END"))
    args = parser.parse_args()

    try:
        ports = list(COMMON_PORTS) if args.common else list(validate_ports(*args.range))
        scan(args.host, ports)
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
