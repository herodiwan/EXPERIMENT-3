"""Experiment 3: Connectionless UDP Client."""

import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 12345


def run_udp_client():
    """Send interactive messages to the UDP server until the user types exit."""
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_address = (SERVER_HOST, SERVER_PORT)

    print("UDP Client Started")

    try:
        while True:
            message = input("Enter message (exit to quit): ")
            if message.lower() == "exit":
                break

            client_socket.sendto(message.encode("utf-8"), server_address)
            response, _ = client_socket.recvfrom(1024)
            print("Server Response:", response.decode("utf-8"))
    finally:
        client_socket.close()


if __name__ == "__main__":
    run_udp_client()
