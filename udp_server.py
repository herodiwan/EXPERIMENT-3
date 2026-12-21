"""Experiment 3: Connectionless UDP Server."""

import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 12345


def start_udp_server():
    """Start the UDP server and echo acknowledgments back to clients."""
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_address = (SERVER_HOST, SERVER_PORT)
    server_socket.bind(server_address)

    print("UDP Server is running...")
    print("Waiting for client messages...")

    try:
        while True:
            message, client_address = server_socket.recvfrom(1024)
            print("Client:", message.decode("utf-8"))
            print("Client Address:", client_address)

            response = "Message received by UDP Server"
            server_socket.sendto(response.encode("utf-8"), client_address)
    except KeyboardInterrupt:
        print("\nUDP Server stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    start_udp_server()
