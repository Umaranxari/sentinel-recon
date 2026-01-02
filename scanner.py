import socket
import argparse
import threading
from queue import Queue
from datetime import datetime

# Global lock for clean output
print_lock = threading.Lock()

def get_args():
    parser = argparse.ArgumentParser(description="Sentinel-Recon: Multi-threaded Asset Discovery")
    parser.add_argument("target", help="Target IP or Hostname")
    parser.add_argument("--ports", "-p", default="1-1024", help="Port range (default: 1-1024)")
    parser.add_argument("--threads", "-t", type=int, default=100, help="Number of threads (default: 100)")
    parser.add_argument("--timeout", type=float, default=0.5, help="Socket timeout (default: 0.5s)")
    return parser.parse_args()

def port_scan(target, port, timeout):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        
        # Connect
        result = s.connect_ex((target, port))
        
        if result == 0:
            # Try to grab a banner if open
            try:
                s.send(b'HEAD / HTTP/1.0\r\n\r\n')
                banner = s.recv(1024).decode().strip()
            except:
                banner = "No Banner"
            
            with print_lock:
                print(f"[+] Port {port} is OPEN | Service: {banner[:50]}")
        s.close()
    except:
        pass

def worker(target, q, timeout):
    while True:
        port = q.get()
        port_scan(target, port, timeout)
        q.task_done()

def main():
    args = get_args()
    target = args.target
    
    # Resolve host
    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print(f"[-] Could not resolve hostname: {target}")
        return

    print(f"\n[*] Starting Sentinel-Recon on {target} ({target_ip})")
    print(f"[*] Started at: {datetime.now()}")
    
    # Parse ports
    start_port, end_port = map(int, args.ports.split('-'))
    
    q = Queue()
    
    # Spin up threads
    for _ in range(args.threads):
        t = threading.Thread(target=worker, args=(target_ip, q, args.timeout))
        t.daemon = True
        t.start()
        
    # Queue jobs
    for port in range(start_port, end_port + 1):
        q.put(port)
        
    q.join()
    print(f"[*] Scan complete.")

if __name__ == "__main__":
    main()
