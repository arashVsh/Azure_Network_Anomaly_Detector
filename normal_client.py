# normal_client.py
import socket, time
from utils_config import load_config

cfg = load_config()
HOST = cfg["HOST"]
PORT = cfg["PORT"]
N_REQ = cfg["NORMAL"]["n_requests"]
PAUSE = cfg["NORMAL"]["pause"]

def generate_normal(n_requests=N_REQ, pause=PAUSE):
    for i in range(n_requests):
        try:
            s = socket.socket()
            s.connect((HOST, PORT))
            s.sendall(b"hello-%d" % i)
            _ = s.recv(1024)
            s.close()
        except Exception as e:
            print("client error:", e)
        time.sleep(pause)
    print("[normal_client] done")

if __name__ == "__main__":
    generate_normal()
