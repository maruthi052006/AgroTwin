import socket
import os
from dotenv import load_dotenv

load_dotenv()

def check_postgres():
    host = "127.0.0.1"
    port = 5432
    
    print(f"--- AgroTwin DB Diagnostic ---")
    print(f"Checking connection to {host}:{port}...")
    
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2)
    try:
        s.connect((host, port))
        print(f"SUCCESS: PostgreSQL port {port} is OPEN.")
    except socket.timeout:
        print(f"ERROR: Connection TIMED OUT. Is Postgres running?")
    except socket.error as e:
        print(f"ERROR: Connection REFUSED ({e}).")
        print(f"TIP: On Windows, check 'Services' and ensure 'PostgreSQL' is 'Running'.")
    finally:
        s.close()

    db_url = os.getenv("DATABASE_URL")
    print(f"\nYour .env DATABASE_URL: {db_url}")

if __name__ == "__main__":
    check_postgres()
