"""CYB 333: local TCP echo server for a controlled classroom demonstration."""

import socket
from datetime import datetime

HOST = "127.0.0.1"  # Loopback only: never exposes this demo to the Internet.
PORT = 5050
BUFFER_SIZE = 1024


def stamp(message: str) -> None:
    """Print a timestamp alongside a status update."""
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] {message}", flush=True)


def run_server() -> None:
    """Accept local clients; stop after a client sends 'bye'."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, PORT))
            server.listen(5)
            server.settimeout(60)
            stamp(f"Server listening on {HOST}:{PORT}")
            stamp("Waiting for clients (60-second accept timeout)...")

            while True:
                try:
                    connection, address = server.accept()
                except socket.timeout:
                    stamp("No more clients; server stopped cleanly.")
                    break

                with connection:
                    connection.settimeout(10)
                    stamp(f"Client connected from {address[0]}:{address[1]}")
                    try:
                        connection.sendall(b"Welcome to the CYB 333 test server!\n")
                    except OSError:
                        stamp("Connection ended before welcome could be sent.")
                        continue

                    should_stop = False
                    while True:
                        try:
                            data = connection.recv(BUFFER_SIZE)
                        except socket.timeout:
                            stamp("Client inactive; closing this connection.")
                            break
                        except ConnectionResetError:
                            stamp("Client disconnected unexpectedly.")
                            break

                        if not data:
                            stamp("Client closed the connection.")
                            break

                        message = data.decode("utf-8", errors="replace").strip()
                        stamp(f"Received from client: {message}")
                        if message.lower() == "bye":
                            connection.sendall(b"Goodbye! Connection closing.\n")
                            stamp("Goodbye sent; closing client connection.")
                            should_stop = True
                            break

                        response = f"Server received: {message}\n"
                        connection.sendall(response.encode("utf-8"))
                        stamp(f"Response sent: {response.strip()}")

                    if should_stop:
                        break

        stamp("Server shut down cleanly.")
    except OSError as error:
        stamp(f"Server error: {error}")


if __name__ == "__main__":
    run_server()
