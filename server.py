# server.py
import socket
from utils_config import load_config

cfg = load_config()
HOST = cfg["HOST"]
PORT = cfg["PORT"]

def run_server(host=HOST, port=PORT):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind((host, port))
    s.listen(5)
    print(f"[server] Listening on {host}:{port}")
    try:
        while True:
            conn, addr = s.accept()
            with conn:
                data = conn.recv(1024)
                if not data:
                    continue
                conn.sendall(data)
    except KeyboardInterrupt:
        print("\n[server] Shutting down.")
    finally:
        s.close()

if __name__ == "__main__":
    run_server()
