# CYB 333 Midterm — Python Socket and Port Scanner

These small Python 3 programs demonstrate basic local TCP client-server communication and rate-limited TCP port scanning for approved targets.

## Requirements

- Python 3.10+ on Windows, macOS, or Linux. **No Anaconda and no extra packages needed.**
- Terminal/Command Prompt or VS Code integrated terminals.

## Part 1: Socket server and client

Open **two terminals** in this directory.

**Terminal A:** `python server.py` (on Windows, `py server.py` also works).

**Terminal B:** `python client.py` (on Windows, `py client.py` also works).

Both programs use **localhost 127.0.0.1, port 5050**. Server prints `listening`, receives a message, responds, and closes after `bye`. It can also handle an earlier port probe that briefly connects and immediately disconnects. Client shows the reply and graceful disconnect. To demonstrate a failure, **run `python client.py` again after the server finishes**; it should print `Connection refused`.

If port 5050 is already in use, change `PORT` to the same unused number in both files and update the README. Do not use real credentials in test messages.

## Part 2: Port scanner

Only run against `127.0.0.1`/`localhost` or `scanme.nmap.org` as explicitly permitted by the assignment.

```shell
python port_scanner.py --host 127.0.0.1 --common
python port_scanner.py --host 127.0.0.1 --range 5048 5052
python port_scanner.py --host scanme.nmap.org --range 21 23
python port_scanner.py --host 127.0.0.1 --range 70000 70001
python port_scanner.py --host not-a-valid-host.invalid --common
python port_scanner.py --host 127.0.0.1 --range 5050 5050
python port_scanner.py --host 127.0.0.1 --range 5040 5060
```

To see an **OPEN** result locally, keep the server running in Terminal A and run the scanner `--range 5048 5052` in Terminal C **before** running the client. If the server's 60-second accept timeout elapses, restart it before scanning. Results for other localhost ports depend on your own computer.

**Unreachable host handling:** For safety, arbitrary targets are rejected before a connection is made; the deliberately invalid `not-a-valid-host.invalid` returns a clear 'not authorized' error. If DNS resolution fails on the authorized host `scanme.nmap.org`, the program reports that DNS error. This fulfills the intent of handling invalid/unreachable hosts without scanning a prohibited third-party address.

Safety controls: strict allowlist, max 100 ports per run, 0.2-second delay between ports, and 0.75-second TCP timeout. A timeout isn't proof that a port is closed; filtered networks can be ambiguous. No service fingerprinting or authentication attempts are performed.

## Evidence checklist (your own screenshots)

1. Server listening with date/time visible in terminal.
2. Client connection, exchanged messages, and clean closure; show both terminals.
3. Client connection refused after server stops.
4. Scanner common ports on localhost, with time and result labels.
5. Scanner custom range including port 5050 while server is running (shows OPEN).
6. Scanner approved `scanme.nmap.org` with only ports 21–23 (if network/DNS accessible); or document your inability to reach it honestly.
7. Scanner invalid port, unauthorized host errors.
8. Scanner performance comparison of a single port and a small range (elapsed seconds).
9. GitHub repository page displaying the three `.py` scripts and README.

Screenshots must come from your computer and show real output (not generated example images). Paste them into your submission and clearly label them.

## Reflection (write it yourself — AI prohibited by course)

In 1–2 pages, describe how you built/tested the socket scripts and scanner, exactly what failed and what you changed, what AI assistance was used (include exact prompts), your safety settings, why permission matters, and what you learned. Include at least one APA-formatted reference about authorized scanning; verify its wording and relevance yourself.

## AI use disclosure

The initial scripts, README structure, test suggestions, and error-handling strategies were assisted by ChatGPT. The student is responsible for reviewing, running, understanding, adapting, and verifying the code and writing their own reflection.
