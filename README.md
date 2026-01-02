# Sentinel-Recon

**A lightweight, threaded network reconnaissance tool built for speed.**

![Demo](demo.gif)
*(Note: Live demo functionality coming soon)*

## Why I Built This
During a recent engagement, I needed a way to quickly fingerprint internal services without the heavy overhead of full Nmap scans. I wanted something that could:
1.  scan large port ranges in seconds.
2.  grab banners immediately to identify legacy services (HTTP, SSH, FTP).
3.  be easily pipeable into other tools.

Most "fast" scanners just check for open ports. Sentinel-Recon attempts a light handshake to pull service banners, which helps prioritize targets during the initial foothold phase.

## Tech Stack
*   **Python 3**: For portability across Linux/Windows targets.
*   **Sockets**: Raw socket manipulation for control over timeouts.
*   **Threading**: Implements a producer-consumer queue model to handle 100+ concurrent connections.

## Features
*   🚀 **Multi-threaded**: Scans 1000 ports in < 5 seconds.
*   🕵️ **Banner Grabbing**: Automatically attempts to fetch service headers (useful for version detection).
*   🛠 **No External Dependencies**: Runs with standard Python libraries.

## Usage

```bash
# Basic scan of top 1000 ports
python3 scanner.py 192.168.1.10 -p 1-1000

# Aggressive scan with 200 threads
python3 scanner.py target.com -p 1-65535 -t 200
```

## Future Improvements
*   [ ] Add JSON output for reporting.
*   [ ] Implement specific probes for non-HTTP services (SMB, RDP).
