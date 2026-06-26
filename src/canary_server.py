import json
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


HOST = "127.0.0.1"
PORT = 8080

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DECOY_FILE = PROJECT_ROOT / "decoy_files" / "confidential_report.txt"
LOG_FILE = PROJECT_ROOT / "logs" / "canary_access_log.jsonl"
BLOCKLIST_FILE = PROJECT_ROOT / "logs" / "blocked_ips.txt"


def load_blocked_ips():
    """Load blocked IP addresses from the blocklist file."""
    if not BLOCKLIST_FILE.exists():
        return set()

    with open(BLOCKLIST_FILE, mode="r", encoding="utf-8") as file:
        return set(line.strip() for line in file if line.strip())


def add_ip_to_blocklist(ip_address):
    """Add an IP address to the local blocklist file."""
    blocked_ips = load_blocked_ips()

    if ip_address not in blocked_ips:
        with open(BLOCKLIST_FILE, mode="a", encoding="utf-8") as file:
            file.write(ip_address + "\n")


def write_alert_log(ip_address, path, user_agent):
    """Write a canary file access event to a JSONL log file."""
    log_entry = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "ip_address": ip_address,
        "path_accessed": path,
        "user_agent": user_agent,
        "event": "canary_file_accessed"
    }

    with open(LOG_FILE, mode="a", encoding="utf-8") as file:
        file.write(json.dumps(log_entry) + "\n")


def print_owner_alert(ip_address, path):
    """Print an alert to the console."""
    print("\nALERT: Canary file accessed")
    print("---------------------------")
    print(f"IP address: {ip_address}")
    print(f"Path accessed: {path}")
    print(f"Action taken: IP added to local blocklist")
    print("---------------------------\n")


class CanaryRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        client_ip = self.client_address[0]
        user_agent = self.headers.get("User-Agent", "Unknown")
        blocked_ips = load_blocked_ips()

        if client_ip in blocked_ips:
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b"Access denied.")
            return

        if self.path == "/" or self.path == "/confidential_report.txt":
            write_alert_log(client_ip, self.path, user_agent)
            add_ip_to_blocklist(client_ip)
            print_owner_alert(client_ip, self.path)

            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()

            with open(DECOY_FILE, mode="rb") as file:
                self.wfile.write(file.read())

            return

        self.send_response(404)
        self.end_headers()
        self.wfile.write(b"File not found.")

    def log_message(self, format, *args):
        """Disable default HTTP request logging."""
        return


def start_server():
    """Start the local canary file server."""
    LOG_FILE.parent.mkdir(exist_ok=True)
    DECOY_FILE.parent.mkdir(exist_ok=True)

    server = HTTPServer((HOST, PORT), CanaryRequestHandler)

    print(f"Canary file server running at http://{HOST}:{PORT}")
    print("Open the link in a browser to trigger the canary file.")
    print("Press Ctrl+C to stop.")

    server.serve_forever()


if __name__ == "__main__":
    start_server()
