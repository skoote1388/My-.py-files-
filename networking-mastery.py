#!/usr/bin/env python3
"""Networking mastery trainer: beginner to Cisco certified, real-world skills."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from mastery_engine import mc, typed, run_app  # noqa: E402

FUND = "Networking Fundamentals"
IP = "IP Addressing & Subnetting"
SW = "Switching & LANs"
RT = "Routing & WANs"
WS = "Wireless, Security & Services"
IOS = "Cisco IOS & Equipment"
OPS = "Network Operations & Troubleshooting"
CERT = "Certifications & Real-World Practice"

CATEGORIES = [FUND, IP, SW, RT, WS, IOS, OPS, CERT]

QUESTIONS = []

# Networking Fundamentals
QUESTIONS += [
    mc("net-osi-layers", FUND, "How many layers are in the OSI model?",
       ["4", "5", "7", "8"], 2,
       "The OSI model has 7 layers: Physical, Data Link, Network, Transport, Session, Presentation, Application."),
    mc("net-osi-l3", FUND, "Which OSI layer is responsible for logical addressing and routing?",
       ["Data Link (Layer 2)", "Network (Layer 3)", "Transport (Layer 4)", "Application (Layer 7)"], 1,
       "Layer 3 handles IP addressing and routing between networks. Layer 2 handles local frame delivery."),
    mc("net-tcp-vs-udp", FUND, "Which statement best compares TCP and UDP?",
       ["TCP is connectionless; UDP is connection-oriented", "TCP provides reliable, ordered delivery; UDP is connectionless and lower overhead",
        "Both guarantee delivery", "UDP is only used for email"], 1,
       "TCP uses handshake, sequencing, and acknowledgments. UDP is faster/lighter but does not guarantee delivery or order."),
    typed("net-http-port", FUND, "What TCP port does HTTPS use by default?", "443",
          "HTTPS uses TCP 443. HTTP uses 80, SSH 22, DNS 53, SMTP 25."),
    mc("net-encapsulation", FUND, "Encapsulation in networking means:",
       ["Encrypting all traffic", "Adding headers/trailers as data moves down the protocol stack",
        "Removing cables", "Assigning IP addresses only"], 1,
       "Each layer wraps data with its own control information (e.g., segment, packet, frame, bits)."),
    mc("net-pdu", FUND, "At Layer 2, the protocol data unit is called a:",
       ["Segment", "Packet", "Frame", "Bit"], 2,
       "Layer 4: segment/datagram, Layer 3: packet, Layer 2: frame, Layer 1: bits."),
    mc("net-mac", FUND, "A MAC address is:",
       ["A 32-bit logical address", "A 48-bit hardware address used on local networks",
        "An IPv6 address", "A DNS name"], 1,
       "MAC addresses are burned-in/assigned Layer 2 addresses, typically written as 6 hex octets."),
    mc("net-switch-vs-router", FUND, "A key difference between a switch and a router is:",
       ["Switches route between networks; routers forward frames within a LAN",
        "Switches primarily forward frames within a LAN; routers forward packets between networks",
        "Both do the same job", "Routers only work with Wi-Fi"], 1,
       "Layer 2 switches use MAC tables in a LAN; routers use routing tables to move packets between networks."),
    mc("net-cable", FUND, "Which cable is commonly used to connect a PC to a switch for Ethernet?",
       ["Coaxial cable", "Fiber only", "Twisted-pair copper (e.g., Cat5e/Cat6)", "Serial rollover only"], 2,
       "Modern Ethernet LAN access commonly uses twisted-pair copper with RJ-45 connectors; fiber is used for longer/faster uplinks."),
    mc("net-latency-bandwidth", FUND, "Bandwidth and latency are:",
       ["The same thing", "Bandwidth is capacity; latency is delay",
        "Latency is capacity; bandwidth is delay", "Only relevant to wireless"], 1,
       "Bandwidth measures how much data can be transmitted over time; latency measures how long it takes to travel."),
]

# IP Addressing & Subnetting
QUESTIONS += [
    mc("ip-ipv4-bits", IP, "An IPv4 address is how many bits long?",
       ["32", "48", "64", "128"], 0,
       "IPv4 addresses are 32 bits, usually written as four dotted decimal octets."),
    typed("ip-mask-24", IP, "What is the dotted-decimal subnet mask for /24?", "255.255.255.0",
          "A /24 prefix means 24 network bits and 8 host bits, mask 255.255.255.0."),
    mc("ip-private", IP, "Which address range is private RFC 1918 space?",
       ["192.168.0.0/16", "11.0.0.0/8", "172.15.0.0/12", "2001:db8::/32"], 0,
       "RFC 1918 private ranges: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16."),
    mc("ip-apipa", IP, "An address in 169.254.0.0/16 on a host usually indicates:",
       ["Normal Internet routing", "APIPA/link-local self-assignment after DHCP failure",
        "A public DNS server", "An IPv6 tunnel"], 1,
       "APIPA means the host could not get a DHCP lease and assigned itself a link-local IPv4 address."),
    mc("ip-default-gateway", IP, "The default gateway is used when:",
       ["A host sends traffic to a destination outside its local subnet",
        "A host sends traffic to itself", "DNS fails", "A switch learns MAC addresses"], 0,
       "Hosts send off-subnet traffic to their default gateway, typically a router interface."),
    mc("ip-cidr", IP, "CIDR notation /26 provides how many usable host addresses on a normal subnet?",
       ["62", "64", "30", "126"], 0,
       "/26 leaves 6 host bits: 2^6 - 2 = 62 usable hosts (network and broadcast reserved)."),
    typed("ip-hosts-27", IP, "How many usable host addresses are in a /27 IPv4 subnet?", "30",
          "/27 has 5 host bits: 2^5 - 2 = 30 usable hosts.",
          accept=["30 hosts"]),
    mc("ip-ipv6-bits", IP, "An IPv6 address is how many bits long?",
       ["32", "64", "128", "256"], 2,
       "IPv6 uses 128-bit addresses, written as hexadecimal groups separated by colons."),
    mc("ip-ipv6-link-local", IP, "Which prefix identifies IPv6 link-local addresses?",
       ["2000::/3", "fc00::/7", "fe80::/10", "::1/128"], 2,
       "fe80::/10 is link-local. 2000::/3 is global unicast, fc00::/7 unique local, ::1 loopback."),
    mc("ip-subnet-purpose", IP, "Subnetting is useful because it:",
       ["Eliminates the need for routers", "Divides networks to improve management, security, and address efficiency",
        "Makes all addresses public", "Disables broadcasts by default everywhere"], 1,
       "Subnetting creates smaller broadcast domains and allows structured addressing and policy boundaries."),
]

# Switching & LANs
QUESTIONS += [
    mc("sw-mac-table", SW, "A switch learns MAC addresses by examining:",
       ["Destination IP addresses", "Source MAC addresses of incoming frames",
        "DNS queries", "TCP port numbers"], 1,
       "Switches record the source MAC and incoming port in the MAC address table."),
    mc("sw-broadcast-domain", SW, "By default, what separates broadcast domains?",
       ["Switch ports", "Routers", "Hubs", "Patch panels"], 1,
       "Routers (Layer 3 boundaries) separate broadcast domains; switches separate collision domains per port."),
    mc("sw-vlan", SW, "A VLAN is:",
       ["A physical cable type", "A logical Layer 2 broadcast domain on a switch",
        "A routing protocol", "A type of firewall"], 1,
       "VLANs segment a switch into separate logical LANs, improving organization and security."),
    mc("sw-trunk", SW, "A trunk link between switches is used to:",
       ["Carry traffic for multiple VLANs", "Connect only one access device",
        "Disable STP", "Assign IP addresses"], 0,
       "Trunks carry multiple VLANs, commonly tagged with IEEE 802.1Q."),
    typed("sw-8021q", SW, "What IEEE standard defines VLAN tagging on Ethernet trunks?", "802.1Q",
          "802.1Q inserts a VLAN tag in Ethernet frames on trunk links.",
          accept=["802.1q", "dot1q", "802.1 q"]),
    mc("sw-stp", SW, "Spanning Tree Protocol (STP) primarily prevents:",
       ["IP conflicts", "Layer 2 switching loops", "DNS spoofing", "Port exhaustion"], 1,
       "STP blocks redundant paths to prevent broadcast storms and unstable MAC tables."),
    mc("sw-access-port", SW, "An access port typically:",
       ["Carries multiple tagged VLANs", "Belongs to one VLAN and connects end devices",
        "Routes between VLANs", "Is only for fiber uplinks"], 1,
       "Access ports are for endpoints like PCs/printers and usually carry untagged traffic for one VLAN."),
    mc("sw-arp", SW, "ARP resolves:",
       ["MAC to hostname", "IPv4 address to MAC address on a local network",
        "IP to subnet mask", "Port to application"], 1,
       "Address Resolution Protocol maps a known IPv4 address to a Layer 2 MAC address."),
    mc("sw-collision", SW, "Modern switched full-duplex Ethernet ports eliminate:",
       ["Broadcast domains", "Collision domains between devices on separate switch ports",
        "The need for IP", "All latency"], 1,
       "Each switch port is its own collision domain; full duplex prevents collisions on that link."),
    mc("sw-native-vlan", SW, "The native VLAN on an 802.1Q trunk is:",
       ["Always VLAN 1 and cannot be changed", "The VLAN whose frames are sent untagged by default",
        "Used only for voice", "A routing VLAN"], 1,
       "Native VLAN frames traverse untagged; mismatched native VLANs cause connectivity/security issues."),
]

# Routing & WANs
QUESTIONS += [
    mc("rt-routing-table", RT, "A router forwards packets based primarily on:",
       ["MAC address table", "Routing table and destination IP address",
        "VLAN database only", "DNS cache"], 1,
       "Routers consult the routing table for the best matching route to the destination IP."),
    mc("rt-static-dynamic", RT, "Static routes differ from dynamic routes because static routes are:",
       ["Learned automatically by OSPF", "Manually configured by an administrator",
        "Always preferred over connected routes", "Only for IPv6"], 1,
       "Static routes are manually configured; dynamic routes are learned via routing protocols."),
    mc("rt-default-route", RT, "A default route is commonly written as:",
       ["127.0.0.1/32", "0.0.0.0/0", "255.255.255.255/32", "169.254.0.0/16"], 1,
       "0.0.0.0/0 matches any IPv4 destination when no more specific route exists."),
    mc("rt-ospf", RT, "OSPF is best described as:",
       ["A distance-vector exterior gateway protocol", "A link-state interior gateway protocol",
        "A Layer 2 protocol", "A WAN encryption standard"], 1,
       "OSPF is a link-state IGP that uses cost and builds a link-state database/shortest-path tree."),
    typed("rt-ospf-algo", RT, "What algorithm does OSPF use to compute shortest paths?", "SPF",
          "OSPF uses Dijkstra's Shortest Path First (SPF) algorithm.",
          accept=["dijkstra", "dijkstra's algorithm", "shortest path first"]),
    mc("rt-nat", RT, "NAT is commonly used to:",
       ["Replace DHCP", "Translate private internal addresses to public addresses",
        "Encrypt VLANs", "Prevent all routing"], 1,
       "Network Address Translation conserves public IPv4 addresses and maps internal/private addresses externally."),
    mc("rt-metric", RT, "A routing metric is:",
       ["A cable length", "A value used to choose the best path among routes",
        "The router hostname", "A VLAN ID"], 1,
       "Metrics vary by protocol (hop count, cost, bandwidth, delay) and influence path selection."),
    mc("rt-ad", RT, "Administrative distance (AD) is used by Cisco routers to:",
       ["Measure cable signal loss", "Rate trustworthiness of route sources",
        "Set interface speed", "Configure VLANs"], 1,
       "When multiple sources provide routes to the same prefix, lower AD is preferred."),
    mc("rt-bgp", RT, "BGP is primarily used for:",
       ["Interior LAN switching", "Routing between autonomous systems on the Internet",
        "Assigning MAC addresses", "Wireless authentication"], 1,
       "Border Gateway Protocol is the path-vector EGP that exchanges routes between autonomous systems."),
    mc("rt-wan", RT, "A WAN connects:",
       ["Devices in one room only", "Networks across large geographic areas",
        "Only wireless clients", "Only Layer 2 switches with no routers"], 1,
       "Wide area networks connect LANs across cities, regions, or globally using provider links/VPNs."),
]

# Wireless, Security & Services
QUESTIONS += [
    mc("ws-wpa3", WS, "Which wireless security standard is currently strongest among these options?",
       ["WEP", "WPA", "WPA2", "WPA3"], 3,
       "WPA3 improves on WPA2 with stronger protections; WEP and WPA are deprecated/insecure."),
    mc("ws-ssid", WS, "An SSID is:",
       ["A wireless encryption key", "The name of a wireless network",
        "A router MAC address", "A firewall rule"], 1,
       "The Service Set Identifier is the Wi-Fi network name broadcast or configured on clients."),
    mc("ws-dhcp", WS, "DHCP's main role is to:",
       ["Resolve names to IP addresses", "Automatically assign IP configuration to hosts",
        "Route packets", "Filter malware"], 1,
       "DHCP provides IP address, mask, gateway, DNS, and other lease options automatically."),
    mc("ws-dhcp-dora", WS, "The DHCPv4 process order is:",
       ["Request, Offer, Discover, Ack", "Discover, Offer, Request, Ack",
        "Offer, Discover, Ack, Request", "Discover, Request, Offer, Ack"], 1,
       "DORA: Discover, Offer, Request, Acknowledge."),
    typed("ws-dns-port", WS, "What port does DNS primarily use?", "53",
          "DNS uses UDP/TCP port 53 (UDP for most queries, TCP for zone transfers/large responses).",
          accept=["udp 53", "tcp 53", "53/udp"]),
    mc("ws-acl", WS, "An ACL on a Cisco device is used to:",
       ["Increase bandwidth", "Permit or deny traffic based on rules",
        "Create VLANs", "Replace routing"], 1,
       "Access Control Lists filter traffic by criteria like source/destination IP, protocol, and ports."),
    mc("ws-firewall", WS, "A stateful firewall differs from a simple packet filter because it:",
       ["Only checks source IP", "Tracks connection state and allows related return traffic",
        "Cannot block ports", "Works only at Layer 1"], 1,
       "Stateful firewalls maintain session state, making filtering more context-aware."),
    mc("ws-vpn", WS, "A VPN primarily provides:",
       ["Physical cabling", "Encrypted tunneling over an untrusted network",
        "Faster Wi-Fi only", "DHCP services"], 1,
       "VPNs create secure tunnels for confidentiality/integrity across public or untrusted networks."),
    mc("ws-port-security", WS, "Switch port security helps by:",
       ["Routing packets faster", "Limiting which MAC addresses can use a port",
        "Assigning DNS names", "Increasing VLAN count"], 1,
       "Port security can restrict/learn MACs and take action (protect/restrict/shutdown) on violations."),
    mc("ws-dmz", WS, "A DMZ is typically used to:",
       ["Store backups only", "Host public-facing services separated from the internal network",
        "Replace internal firewalls", "Disable NAT"], 1,
       "A DMZ isolates internet-exposed services (web/mail/DNS) from internal resources."),
]

# Cisco IOS & Equipment
QUESTIONS += [
    mc("ios-modes", IOS, "In Cisco IOS, which mode is indicated by the prompt Router# ?",
       ["User EXEC mode", "Privileged EXEC mode", "Global configuration mode", "Interface mode"], 1,
       "Router> is user EXEC; Router# is privileged EXEC; Router(config)# is global config."),
    mc("ios-config-t", IOS, "Which command enters global configuration mode from privileged EXEC?",
       ["enable", "configure terminal", "interface g0/0", "show running-config"], 1,
       "`configure terminal` (conf t) enters global configuration mode."),
    typed("ios-save", IOS, "What command saves the running config to NVRAM on classic Cisco IOS?", "copy running-config startup-config",
          "This copies the active config to startup config in NVRAM. Short forms like `wr` exist on some platforms but the full command is preferred.",
          accept=["copy run start", "wr", "write memory", "copy running-config startup-config"]),
    mc("ios-show-run", IOS, "Which command displays the current active configuration?",
       ["show startup-config", "show running-config", "show ip route", "show version"], 1,
       "`show running-config` shows the active config in RAM; startup-config is stored in NVRAM."),
    mc("ios-vlan-create", IOS, "To create VLAN 10 on a Cisco switch, you typically enter:",
       ["ip vlan 10", "vlan 10", "switchport vlan 10", "router vlan 10"], 1,
       "In global config, `vlan 10` creates/enters VLAN configuration; access assignment uses `switchport access vlan 10`."),
    mc("ios-port-access", IOS, "Which command assigns an access port to VLAN 20?",
       ["switchport mode trunk", "switchport access vlan 20", "vlan access 20", "ip access-group 20 in"], 1,
       "On an interface: `switchport mode access` then `switchport access vlan 20`."),
    mc("ios-ssh", IOS, "Why is SSH preferred over Telnet for Cisco device management?",
       ["SSH is faster on all links", "SSH encrypts the session; Telnet sends data in clear text",
        "Telnet cannot configure routers", "SSH uses no authentication"], 1,
       "SSH provides encrypted remote management; Telnet exposes credentials and commands."),
    mc("ios-interfaces", IOS, "Which command shows interface status, protocol, and IP information briefly?",
       ["show ip interface brief", "show mac address-table", "show arp", "show cdp neighbors detail"], 0,
       "`show ip interface brief` gives a quick view of interfaces, IPs, and up/down status."),
    mc("ios-cdp", IOS, "Cisco Discovery Protocol (CDP) is used to:",
       ["Route packets", "Discover directly connected Cisco devices",
        "Assign IP addresses", "Encrypt traffic"], 1,
       "CDP is a Layer 2 Cisco proprietary protocol for discovering neighboring Cisco device information."),
    mc("ios-console", IOS, "The console port on Cisco equipment is primarily used for:",
       ["High-speed data transfer", "Out-of-band initial/local management access",
        "Connecting to the Internet", "Power over Ethernet"], 1,
       "Console access works even without network config; it's essential for initial setup and recovery."),
]

# Network Operations & Troubleshooting
QUESTIONS += [
    mc("ops-troubleshoot-model", OPS, "A good troubleshooting approach starts with:",
       ["Replacing hardware immediately", "Identifying and clearly defining the problem",
        "Rebooting every device", "Changing many variables at once"], 1,
       "Structured troubleshooting: define problem, gather info, hypothesize, test, implement, verify, document."),
    typed("ops-ping", OPS, "What command tests basic IP reachability using ICMP echo?", "ping",
          "Ping sends ICMP Echo Requests and measures replies/latency; it verifies basic Layer 3 reachability.",
          accept=["ping command"]),
    mc("ops-traceroute", OPS, "Traceroute/tracert is primarily used to:",
       ["Assign IP addresses", "Show the path/hops packets take to a destination",
        "Test switch port security", "Configure VLANs"], 1,
       "Traceroute reveals each hop along the route, helping locate where packets are delayed or dropped."),
    mc("ops-show-ip-route", OPS, "On a Cisco router, which command displays the routing table?",
       ["show interfaces", "show ip route", "show vlan brief", "show running-config | include route"], 1,
       "`show ip route` displays known networks, next hops, AD/metric, and route sources."),
    mc("ops-layers", OPS, "Troubleshooting from Layer 1 upward is called:",
       ["Top-down approach", "Bottom-up approach", "Divide and conquer only", "Random replacement"], 1,
       "Bottom-up starts at physical connectivity and moves up; top-down starts at application. Choose based on symptoms."),
    mc("ops-dns-issue", OPS, "A user can ping 8.8.8.8 but cannot browse by name. The likely issue is:",
       ["Physical cable", "DNS resolution", "VLAN trunking", "STP loop"], 1,
       "IP connectivity works, but name resolution fails; check DNS settings/server reachability."),
    mc("ops-duplex", OPS, "A duplex mismatch often causes:",
       ["No link light at all", "Slow performance, late collisions, and errors",
        "Immediate DHCP failure only", "Wrong VLAN assignment"], 1,
       "Duplex mismatches produce collisions/errors and poor throughput; verify speed/duplex on both ends."),
    mc("ops-wireshark", OPS, "Wireshark is primarily used for:",
       ["Cable termination", "Packet capture and protocol analysis",
        "Router configuration backup", "IP address assignment"], 1,
       "Wireshark captures and inspects packets for troubleshooting, security analysis, and learning protocols."),
    mc("ops-netstat", OPS, "Which tool/command shows active connections and listening ports on a host?",
       ["arp -a", "netstat or ss", "ipconfig /flushdns", "traceroute"], 1,
       "`netstat` (or `ss` on modern Linux) shows sockets, ports, and connection states."),
    mc("ops-doc", OPS, "After resolving a network incident, you should:",
       ["Skip documentation to save time", "Document symptoms, cause, fix, and lessons learned",
        "Erase logs", "Change all passwords randomly"], 1,
       "Documentation improves future response, change tracking, and team knowledge."),
]

# Certifications & Real-World Practice
QUESTIONS += [
    mc("cert-ccna", CERT, "Cisco CCNA primarily validates:",
       ["Advanced data center design only", "Foundational networking knowledge and skills across network fundamentals, access, IP connectivity, services, security, and automation",
        "Only wireless design", "Only programming"], 1,
       "CCNA is Cisco's associate-level certification covering core networking domains and hands-on fundamentals."),
    mc("cert-comptia", CERT, "Which CompTIA certification is a common vendor-neutral networking entry point?",
       ["Security+", "Network+", "CySA+", "CASP+"], 1,
       "Network+ covers vendor-neutral networking concepts; Security+ focuses on security."),
    mc("cert-ccnp", CERT, "CCNP is generally considered:",
       ["Entry-level", "Associate-level", "Professional-level above CCNA", "Retired only"], 2,
       "CCNP is Cisco professional-level certification, requiring deeper implementation and troubleshooting skills."),
    mc("cert-lab", CERT, "The best way to build Cisco CLI skills without physical gear is:",
       ["Only reading books", "Hands-on labs in Packet Tracer, GNS3, EVE-NG, or real equipment",
        "Memorizing commands without practice", "Watching videos only"], 1,
       "Hands-on practice builds muscle memory and troubleshooting skill; simulators/emulators are excellent starting points."),
    typed("cert-packet-tracer", CERT, "What Cisco network simulator is commonly used by CCNA students?", "Packet Tracer",
          "Cisco Packet Tracer is widely used for learning Cisco networking and CCNA labs.",
          accept=["cisco packet tracer"]),
    mc("cert-realworld", CERT, "In real-world networking, change management is important because:",
       ["It slows all work unnecessarily", "It reduces risk by planning, reviewing, testing, and documenting changes",
        "It replaces backups", "Only managers need it"], 1,
       "Change control prevents outages, ensures rollback plans, and creates accountability."),
    mc("cert-hardening", CERT, "A basic Cisco device hardening step is:",
       ["Use Telnet for simplicity", "Disable unused services/ports and use strong encrypted management",
        "Use default passwords", "Put all ports in VLAN 1"], 1,
       "Hardening includes SSH, strong passwords/AAA, disabling unused ports/services, and patching."),
    mc("cert-automation", CERT, "Network automation commonly uses:",
       ["Only manual console typing forever", "APIs, scripts, and tools like Python/Ansible",
        "Only spreadsheets", "Only SNMPv1"], 1,
       "Modern networks use automation for consistency, speed, and reduced human error; CCNA includes automation basics."),
    mc("cert-troubleshoot-real", CERT, "A production outage ticket should include:",
       ["Only 'network broken'", "Impact, scope, symptoms, timeline, tests performed, and next steps",
        "Just a screenshot", "No timestamps"], 1,
       "Clear incident records speed resolution, escalation, and postmortem analysis."),
    mc("cert-career", CERT, "For a networking career, employers value most:",
       ["Certs alone with no hands-on skill", "Certs plus hands-on labs, troubleshooting, and communication",
        "Only theory", "Only knowing one vendor command"], 1,
       "Certifications open doors, but practical troubleshooting, documentation, and teamwork make you effective."),
]

STUDY = {
    FUND: """NETWORKING FUNDAMENTALS
  OSI Model (7 layers): Physical, Data Link, Network, Transport, Session, Presentation, Application.
  TCP/IP Model: Network Access, Internet, Transport, Application.
  Encapsulation: data -> segment/datagram -> packet -> frame -> bits.

KEY DEVICES
  Switch (L2): forwards frames by MAC address within LAN; separates collision domains.
  Router (L3): forwards packets between networks by IP routing table.
  Firewall: filters traffic by policy; stateful firewalls track connections.
  AP/WLC: provides wireless access; controllers manage enterprise WLANs.

PROTOCOLS AND PORTS
  HTTP 80, HTTPS 443, SSH 22, Telnet 23, DNS 53, DHCP 67/68, SMTP 25, FTP 20/21, RDP 3389.
  TCP: reliable, ordered, connection-oriented. UDP: connectionless, low overhead.

PERFORMANCE
  Bandwidth: capacity. Latency: delay. Jitter: variation in delay. Loss: dropped packets.
  Good design considers throughput, redundancy, security, and manageability.""",

    IP: """IP ADDRESSING AND SUBNETTING
  IPv4: 32-bit dotted decimal. IPv6: 128-bit hex groups.
  Private IPv4 (RFC 1918): 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.
  APIPA: 169.254.0.0/16 when DHCP fails. Loopback: 127.0.0.1, ::1.

SUBNETTING
  Prefix /CIDR indicates network bits. Hosts bits determine address count.
  Usable hosts = 2^(host bits) - 2 (network + broadcast), except special cases like /31,/32.
  /24 = 255.255.255.0, 254 usable. /26 = 255.255.255.192, 62 usable. /27 = 255.255.255.224, 30 usable.

IPv6 BASICS
  Global unicast: 2000::/3. Link-local: fe80::/10. Unique local: fc00::/7.
  No broadcast; uses multicast and Neighbor Discovery Protocol (NDP).
  SLAAC can auto-configure addresses; DHCPv6 can provide stateful config.""",

    SW: """SWITCHING AND LANS
  Switch learns source MACs -> builds MAC table (CAM). Unknown unicast/broadcast/flood behavior matters.
  Collision domain: per switch port (full duplex). Broadcast domain: bounded by routers/VLANs.

VLANS AND TRUNKS
  VLAN: logical L2 segmentation. Access port: one VLAN, end devices. Trunk: multiple VLANs.
  802.1Q tags frames on trunks; native VLAN is untagged (must match on both ends).
  Inter-VLAN routing requires L3 device: router-on-a-stick or L3 switch SVI.

STP AND RESILIENCY
  STP prevents L2 loops by blocking redundant paths. Root bridge election uses bridge ID.
  Loops cause broadcast storms, MAC instability, high CPU.
  EtherChannel bundles links for bandwidth/redundancy (LACP/PAgP concepts).""",

    RT: """ROUTING AND WANS
  Router selects best path by longest prefix match, then AD, then metric.
  Connected routes are most trusted; static and dynamic routes fill routing table.

ROUTING TYPES
  Static: manual, simple, no overhead, no automatic failover unless designed.
  Dynamic IGPs: OSPF (link-state, cost, SPF/Dijkstra), EIGRP (Cisco advanced distance-vector/hybrid traits), RIP (legacy).
  EGP: BGP routes between autonomous systems.

NAT AND WAN
  NAT/PAT translates private to public addresses; conserves IPv4 and hides internal addressing.
  Default route 0.0.0.0/0 catches unknown destinations.
  WAN technologies: MPLS, Metro Ethernet, broadband, cellular, VPN overlays (IPsec/SSL).""",

    WS: """WIRELESS, SECURITY, AND SERVICES
  Wi-Fi: 2.4 GHz (longer range, more interference) vs 5/6 GHz (more channels, higher throughput).
  Security: WPA2/WPA3 preferred; avoid WEP/WPA. Enterprise uses 802.1X/RADIUS.

CORE SERVICES
  DHCP DORA: Discover, Offer, Request, Ack. Provides IP, mask, gateway, DNS.
  DNS resolves names to IPs; records include A/AAAA/CNAME/MX/TXT.
  NTP synchronizes time - critical for logs, certs, and troubleshooting.

NETWORK SECURITY BASICS
  ACLs filter traffic. Firewalls enforce zones/policies. VPNs encrypt tunnels.
  Port security limits MACs on switch ports. DHCP snooping, DAI, and 802.1X harden access layer.
  Segmentation (VLANs/DMZ) limits blast radius.""",

    IOS: """CISCO IOS AND EQUIPMENT
  Modes: User EXEC `>`, Privileged EXEC `#`, Global config `(config)#`, Interface `(config-if)#`.
  Navigation: `enable`, `configure terminal`, `interface ...`, `end`, `exit`.

ESSENTIAL COMMANDS
  show running-config / startup-config, show ip interface brief, show ip route,
  show vlan brief, show interfaces status, show cdp neighbors, show mac address-table.
  Save: copy running-config startup-config. Erase startup carefully.

BASIC CONFIG
  Hostname, secure passwords, SSH (domain-name, RSA key, local user, vty transport ssh).
  Interface: description, ip address, no shutdown. VLAN: vlan N, name, switchport access/trunk.
  Management: console/VTY passwords or AAA, banners, logging, NTP.

REAL EQUIPMENT
  Cisco Catalyst switches, ISR/CSR routers, Meraki/cloud-managed, WLCs, ASA/Firepower.
  Always verify platform syntax; IOS, IOS-XE, NX-OS differ.""",

    OPS: """NETWORK OPERATIONS AND TROUBLESHOOTING
  Structured method: identify problem, gather info, hypothesize, test, fix, verify, document.
  Approaches: bottom-up (L1->L7), top-down (L7->L1), divide-and-conquer.

CORE TOOLS
  ping: reachability/latency. traceroute: path. ipconfig/ifconfig/ip: host config.
  arp -a / ip neigh: L2 mapping. netstat/ss: ports/connections. nslookup/dig: DNS.
  Wireshark/tcpdump: packet capture. SNMP/syslog/NetFlow: monitoring.

COMMON ISSUES
  Physical: bad cable, wrong port, duplex mismatch, shutdown interface.
  L2/L3: wrong VLAN, trunk/native mismatch, missing gateway/route, IP conflict, subnet mask error.
  Services: DHCP scope exhausted, DNS wrong/unreachable, ACL blocking, NAT misconfig.
  Always change one thing at a time and confirm rollback plan in production.""",

    CERT: """CERTIFICATIONS AND REAL-WORLD PRACTICE
  Entry: CompTIA Network+ (vendor-neutral), Cisco CCNA (foundational Cisco/enterprise networking).
  Next: CCNP Enterprise/Security, CompTIA Security+, cloud networking certs, vendor specialties.

CCNA DOMAINS (HIGH LEVEL)
  Network fundamentals, network access, IP connectivity, IP services, security fundamentals, automation/programmability.
  Know concepts and CLI basics: VLANs, trunking, OSPF, ACLs, NAT, DHCP/DNS, SSH, troubleshooting.

REAL-WORLD SKILLS
  Lab relentlessly: Packet Tracer, GNS3, EVE-NG, CML, or used Cisco gear.
  Read configs, draw diagrams, document changes, and practice ticket-style troubleshooting.
  Learn basics of automation (Python, Ansible, REST APIs, JSON/YANG) and security hardening.
  On the job: change management, backups, monitoring, clear communication, and safe rollback plans.""",
}

EXAM_OVERVIEW = """PATH: BEGINNER TO CISCO CERTIFIED
  1) Foundations: OSI/TCP-IP, Ethernet, IP addressing, DNS/DHCP, basic security.
  2) CCNA prep: subnetting fluency, switching/VLANs/STP, routing/OSPF, NAT, ACLs, wireless, automation basics.
  3) Hands-on: build labs daily. Configure, break, troubleshoot, and document.
  4) Professional growth: CCNP, security/cloud/wireless specialization, automation.

STUDY LOOP
  Weekly: 2 study sections + 2 category mastery runs + 1 all-topics review.
  Daily: 30-60 min lab + 10-20 quiz questions + review missed explanations.
  Before exam: focus on weak categories, timed practice, and CLI/config interpretation.

LAB IDEAS (REAL-WORLD)
  Build a small Cisco lab: 2 switches, 1 router, VLANs, trunk, router-on-a-stick, DHCP, SSH.
  Configure OSPF between two routers; verify with show ip route / show ip ospf neighbor.
  Implement ACLs to permit/deny specific traffic; test with ping/telnet/curl.
  Capture DHCP DORA and DNS queries in Wireshark.
  Practice recovery: wrong VLAN, bad mask, shutdown port, missing route.

EXAM/CAREER TIPS
  Subnet quickly and accurately - it's a core skill.
  Read every exhibit/config carefully; check interface status, VLAN, mask, gateway.
  Prefer the safest operational answer: verify, backup, test, rollback plan.
  Certs matter, but employers hire for troubleshooting, communication, and reliable execution.
  Verify current exam objectives on Cisco/CompTIA official sites before testing."""

CONFIG = {
    "title": "Networking Mastery Trainer",
    "subtitle": "Beginner to Cisco certified: real-world skills, equipment, and exam prep.",
    "progress_file": os.path.expanduser("~/.networking-mastery-progress.json"),
    "categories": CATEGORIES,
    "questions": QUESTIONS,
    "study": STUDY,
    "exam_overview": EXAM_OVERVIEW,
    "disclaimer": (
        "Study aid only. Verify current objectives with Cisco/CompTIA/vendor docs. "
        "Practice only on labs or systems you are authorized to manage."
    ),
}


if __name__ == "__main__":
    try:
        run_app(CONFIG)
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
