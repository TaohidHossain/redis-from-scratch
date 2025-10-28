import socket
import threading


class TCPServer:
    def __init__(self, host="localhost", port=6379) -> None:
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) # SO_REUSEADDR OR SO_REUSEPORT
        self.server_socket.bind((host, port))
        self.server_socket.listen(2) # Backlog of 2 connections
        print(f"Server listening on {host}:{port}")
    
    def handle_client(self, conn: socket.socket, addr: str) -> None:
        print(f"Connection from {addr} has been established.")
        try:
            while(True):
                data = conn.recv(1024).decode('utf-8').strip()
                if not data:
                    break
                if data.upper() == "PING":
                    conn.send(b"PONG\n")
                else:
                    conn.send(b"-ERR: Unknown command\n")
        except Exception as e:
            print(f"Error handling client {addr}: {e}")
        finally:
            conn.close()
            print(f"Connection from {addr} closed.")

    def start_server(self) -> None:
        try:
            while(True):
                conn, addr = self.server_socket.accept()
                client_thread = threading.Thread(target=self.handle_client, args=(conn, addr))
                client_thread.start()
        except KeyboardInterrupt:
            print("\nShutting down server...")
        finally:
            self.server_socket.close()


if __name__ == "__main__":
    server = TCPServer()
    server.start_server()
