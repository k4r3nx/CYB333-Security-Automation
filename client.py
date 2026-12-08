"""CYB 333: simple TCP client for the local classroom server."""

import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5050
BUFFER_SIZE = 1024


def stamp(message: str) -> None:
    """Print a timestamp alongside a status update."""
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}", flush=True)


def run_client() -> None:
    """Connect, exchange two messages, and disconnect gracefully."""
    try:
        with socket.create_connection((HOST, PORT), timeout=5) as client:
            client.settimeout(5)
            stamp(f"Connected to server at {HOST}:{PORT}")
            welcome = client.recv(BUFFER_SIZE).decode("utf-8", errors="replace").strip()
            stamp(f"Server says: {welcome}")

            for message in ("Hello from the CYB 333 client!", "bye"):
                stamp(f"Sending: {message}")
                client.sendall(message.encode("utf-8"))
                response = client.recv(BUFFER_SIZE)
                if not response:
                    stamp("Server closed the connection before responding.")
                    break
                stamp(f"Server replied: {response.decode('utf-8', errors='replace').strip()}")

        stamp("Client disconnected cleanly.")
    except ConnectionRefusedError:
        stamp("Connection refused: the server is not running on localhost:5050.")
    except socket.timeout:
        stamp("Connection timed out: server did not respond in time.")
    except OSError as error:
        stamp(f"Connection error: {error}")


if __name__ == "__main__":
    run_client()
