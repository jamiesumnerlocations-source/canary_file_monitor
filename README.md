# Canary File Monitor

## Project Summary

A small Python cybersecurity demo that serves a mock sensitive file through a local web server and logs access attempts.

When the decoy file is accessed, the programme records the event, adds the visitor IP address to a local blocklist, and blocks repeat access from that same IP at the application level.

This project was built to practise defensive security monitoring concepts, basic Python web server behaviour, structured logging, and simple access-control logic.

## Important Safety Note

This project is designed for local learning and portfolio demonstration only.

It should not be exposed to the public internet, used against real users, or connected to real sensitive files. The included decoy file contains no real confidential information.

This version does not modify the Windows firewall or any system-level security settings. Blocking is handled inside the Python application using a local blocklist file.

## Problem It Demonstrates

Organisations sometimes use canary files or honeypot-style assets to detect suspicious access. If a file that should not normally be opened is accessed, that event can be treated as a signal for investigation.

This project demonstrates a simple version of that idea:

* create a harmless decoy file
* monitor access to it
* log the access event
* alert the owner
* block repeat access from the same IP address

## Features

* Hosts a mock confidential file locally
* Logs access attempts in JSONL format
* Records timestamp, IP address, requested path and user-agent
* Adds accessing IP addresses to a local blocklist
* Blocks repeat access from previously logged IPs
* Prints an alert to the console when the canary file is accessed
* Uses only the Python standard library

## Project Structure

```text
canary-file-monitor/
├── README.md
├── decoy_files/
│   └── confidential_report.txt
├── logs/
│   └── .gitkeep
├── src/
│   └── canary_server.py
├── .gitignore
└── requirements.txt
```

## How to Run

From the project root, run:

```bash
python src/canary_server.py
```

The server will start locally at:

```text
http://127.0.0.1:8080
```

To trigger the canary file, open this address in a browser:

```text
http://127.0.0.1:8080/confidential_report.txt
```

## Expected Behaviour

On first access, the programme should:

1. Display the mock decoy file.
2. Print an alert in the terminal.
3. Write the access event to a log file.
4. Add the IP address to the local blocklist.

On second access from the same IP address, the programme should return:

```text
Access denied.
```

## Example Console Alert

```text
ALERT: Canary file accessed
---------------------------
IP address: 127.0.0.1
Path accessed: /confidential_report.txt
Action taken: IP added to local blocklist
---------------------------
```

## Example Log Entry

Access events are written to:

```text
logs/canary_access_log.jsonl
```

Example log entry:

```json
{"timestamp": "2026-06-22T16:45:10", "ip_address": "127.0.0.1", "path_accessed": "/confidential_report.txt", "user_agent": "Mozilla/5.0", "event": "canary_file_accessed"}
```

## Skills Demonstrated

* Python scripting
* Basic HTTP server behaviour
* File and folder handling
* Structured JSONL logging
* Defensive security monitoring concepts
* Canary file / honeypot-style detection
* Simple access-control logic
* Writing safe portfolio projects using mock data

## What I Learned

This project helped me understand how a canary-style file can be used as a basic detection mechanism. It also helped me practise recording security-relevant events in a structured format and thinking about how alerts, logs and blocking logic can work together.

## Limitations

This is a deliberately simple local demo.

Current limitations include:

* It only runs locally by default.
* It does not modify real firewall rules.
* It does not send email, SMS or desktop notifications.
* It does not include authentication.
* It does not detect local file opening outside the Python server.
* It is not designed for production use.

## Future Improvements

* Add an email or desktop notification when the canary file is accessed.
* Add command-line arguments for host, port and file path.
* Export a summary report of access attempts.
* Add a simple dashboard showing logged events.
* Add unit tests.
* Add optional Windows Firewall integration as a clearly separated advanced feature.
* Add detection of repeated access attempts over time.
* Add support for multiple decoy files.
