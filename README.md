
# CYB 333 Midterm - Python Networking Tools

## Project Overview

This project includes two Python networking exercises: a basic client-server connection and a TCP port scanner. The purpose is to practice working with sockets, understand how devices communicate over a network, and use Python to automate simple security checks.

## Requirements

- Python 3
- Visual Studio Code or another code editor
- Terminal or PowerShell

No additional Python libraries are required.

## Part 1: Socket Connection

The first exercise uses two Python scripts:

- `server.py` - Listens for incoming connections on localhost.
- `client.py` - Connects to the server, sends a message, and receives a response.

Both scripts use `127.0.0.1` and port `5050`.

### How to Run

Open two terminals in VS Code.

Start the server in the first terminal:

```powershell
py server.py
```

Then run the client in the second terminal:

```powershell
py client.py
```

The programs demonstrate message exchange, connection handling, and clean disconnection.

Running the client while the server is offline also demonstrates how connection errors are handled.

## Part 2: Port Scanner

The second exercise uses `port_scanner.py` to check whether TCP ports are open or closed.

### Example Commands

Scan common ports:

```powershell
py port_scanner.py --common
```

Scan a custom range:

```powershell
py port_scanner.py --range 5048 5052
```

Test invalid port numbers:

```powershell
py port_scanner.py --range 70000 70001
```

The scanner displays port results, handles invalid inputs, and reports the time taken to complete a scan.

## Security Considerations

The scanner is restricted to approved testing targets. It includes connection timeouts, delays between scan attempts, and a limit on the number of ports scanned.

An open port does not automatically mean a system is vulnerable. The results would need further investigation during an actual security assessment.

## AI Assistance

ChatGPT assisted with the initial Python scripts, code organization, and troubleshooting. I used VS Code and Python to run the programs and test their functionality.
