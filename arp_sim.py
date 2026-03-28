#!/usr/bin/env python3
"""ARP protocol simulator — zero-dep."""

class ARPTable:
    def __init__(self): self.entries={}; self.log=[]
    def add(self, ip, mac, static=False):
        self.entries[ip]={"mac":mac,"static":static}
        self.log.append(f"Added {ip} -> {mac} ({'static' if static else 'dynamic'})")
    def lookup(self, ip):
        if ip in self.entries: return self.entries[ip]["mac"]
        return None
    def request(self, src_ip, src_mac, dst_ip, network):
        self.log.append(f"ARP Request: Who has {dst_ip}? Tell {src_ip}")
        for host in network:
            if host["ip"]==dst_ip:
                self.log.append(f"ARP Reply: {dst_ip} is at {host['mac']}")
                self.add(dst_ip,host["mac"]); host["arp"].add(src_ip,src_mac)
                return host["mac"]
        self.log.append(f"ARP: No reply for {dst_ip}"); return None
    def show(self):
        print("ARP Table:")
        for ip,e in self.entries.items(): print(f"  {ip:>15} -> {e['mac']} ({('static' if e['static'] else 'dynamic')})")

if __name__=="__main__":
    hosts=[{"ip":"192.168.1.1","mac":"AA:BB:CC:DD:EE:01","arp":ARPTable()},
           {"ip":"192.168.1.2","mac":"AA:BB:CC:DD:EE:02","arp":ARPTable()},
           {"ip":"192.168.1.3","mac":"AA:BB:CC:DD:EE:03","arp":ARPTable()}]
    h0=hosts[0]
    h0["arp"].request(h0["ip"],h0["mac"],"192.168.1.2",hosts)
    h0["arp"].request(h0["ip"],h0["mac"],"192.168.1.3",hosts)
    h0["arp"].request(h0["ip"],h0["mac"],"192.168.1.99",hosts)
    h0["arp"].show()
    print("\nLog:"); [print(f"  {l}") for l in h0["arp"].log]
