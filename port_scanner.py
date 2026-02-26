import socket
from datetime import datetime

def port_scanner(target_ip, port_list):
    print("-" * 50)
    print(f"Scanning Target: {target_ip}")
    print(f"Scanning started at: {str(datetime.now())}")
    print("-" * 50)

    for port in port_list:
        # Create a TCP socket object
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Set a timeout of 1 second for each connection attempt
        socket.setdefaulttimeout(1)
        
        # returns 0 if the connection is successful (port open)
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"[+] Port {port}: OPEN")
        else:
            # You can comment the next line if you only want to see open ports
            print(f"[-] Port {port}: CLOSED")
            
        s.close()

# Configuration
target = "8.8.8.8" # Google DNS (You can change this to any IP)
ports = [21, 22, 80, 443, 3306, 8080]

if __name__ == "__main__":
    port_scanner(target, ports)
