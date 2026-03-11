#!/usr/bin/env python3
"""ARP protocol simulator — zero dependencies."""

class ARPTable:
    def __init__(self):
        self.table = {}  # ip -> (mac, ttl)
        self.pending = {}  # ip -> [callbacks]
    def add(self, ip, mac, ttl=300):
        self.table[ip] = (mac, ttl)
    def lookup(self, ip):
        entry = self.table.get(ip)
        return entry[0] if entry else None
    def remove(self, ip):
        self.table.pop(ip, None)
    def entries(self):
        return {ip: mac for ip, (mac, _) in self.table.items()}

class Host:
    def __init__(self, ip, mac):
        self.ip = ip; self.mac = mac; self.arp = ARPTable()
    def send_arp_request(self, target_ip, network):
        return network.broadcast_arp(self, target_ip)
    def receive_arp_request(self, sender_ip, sender_mac, target_ip):
        self.arp.add(sender_ip, sender_mac)
        if target_ip == self.ip:
            return (self.ip, self.mac)
        return None

class Network:
    def __init__(self):
        self.hosts = []
    def add_host(self, host):
        self.hosts.append(host)
    def broadcast_arp(self, sender, target_ip):
        for host in self.hosts:
            if host is sender: continue
            reply = host.receive_arp_request(sender.ip, sender.mac, target_ip)
            if reply:
                sender.arp.add(reply[0], reply[1])
                return reply[1]
        return None

def test():
    net = Network()
    h1 = Host("192.168.1.1", "AA:BB:CC:DD:EE:01")
    h2 = Host("192.168.1.2", "AA:BB:CC:DD:EE:02")
    h3 = Host("192.168.1.3", "AA:BB:CC:DD:EE:03")
    for h in [h1, h2, h3]: net.add_host(h)
    mac = h1.send_arp_request("192.168.1.2", net)
    assert mac == "AA:BB:CC:DD:EE:02", f"Expected h2's MAC, got {mac}"
    assert h1.arp.lookup("192.168.1.2") == "AA:BB:CC:DD:EE:02"
    assert h2.arp.lookup("192.168.1.1") == "AA:BB:CC:DD:EE:01"  # learned from request
    assert h1.send_arp_request("192.168.1.99", net) is None  # unknown host
    print("ARP simulation passed!")

if __name__ == "__main__":
    test()
