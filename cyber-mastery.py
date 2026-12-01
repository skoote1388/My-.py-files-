#!/usr/bin/env python3
"""Cybersecurity mastery trainer: study notes, mastery quiz, exam plan."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from mastery_engine import mc, typed, run_app  # noqa: E402

SEC = "Security Fundamentals"
NET = "Networking & Protocols"
CRY = "Cryptography"
AUTH = "Authentication & Access Control"
WEB = "Web & Application Security"
SYS = "System & Endpoint Security"
DEF = "Network Defense & Monitoring"
IR = "Incident Response & Forensics"
GRC = "Governance, Risk & Compliance"

CATEGORIES = [SEC, NET, CRY, AUTH, WEB, SYS, DEF, IR, GRC]

QUESTIONS = []

QUESTIONS += [
    mc(
        "sec-cia-integrity",
        SEC,
        "Which part of the CIA triad ensures that data has not been altered without authorization?",
        ["Integrity", "Confidentiality", "Availability", "Non-repudiation"],
        0,
        "Integrity means data is accurate and unaltered. Confidentiality keeps data secret, and availability keeps it accessible when needed.",
    ),
    mc(
        "sec-cia-confidentiality",
        SEC,
        "Which control most directly supports confidentiality?",
        ["Encryption and least-privilege access", "Backups and load balancing", "Hashing and digital signatures", "Uptime monitoring"],
        0,
        "Confidentiality is about preventing unauthorized disclosure. Encryption and restricting access to only those who need it are core controls.",
    ),
    mc(
        "sec-cia-availability",
        SEC,
        "Which practice best supports the availability of a service?",
        ["Redundancy, backups, and monitoring", "Using one server with no failover", "Disabling logging", "Sharing admin passwords"],
        0,
        "Availability keeps systems and data usable. Redundancy, backups, monitoring, and recovery planning reduce downtime.",
    ),
    mc(
        "sec-vulnerability",
        SEC,
        "What is a vulnerability?",
        ["A weakness that could be exploited", "An attacker with a motive", "A confirmed data breach", "A type of firewall rule"],
        0,
        "A vulnerability is a weakness in a system, process, or control. A threat is something that could exploit it, and risk combines likelihood and impact.",
    ),
    mc(
        "sec-risk-formula",
        SEC,
        "In risk assessment, risk is best described as which combination?",
        ["Likelihood and impact", "Confidentiality and integrity", "Authentication and authorization", "Encryption and hashing"],
        0,
        "Risk is commonly expressed as likelihood multiplied by impact. Controls reduce likelihood, impact, or both.",
    ),
    mc(
        "sec-defense-in-depth",
        SEC,
        "What does defense in depth mean?",
        [
            "Using multiple layers of controls so one failure does not expose everything",
            "Relying on a single strong firewall",
            "Keeping all security decisions secret from staff",
            "Only patching systems once per year",
        ],
        0,
        "Defense in depth layers preventive, detective, and corrective controls across people, process, and technology.",
    ),
    mc(
        "sec-least-privilege",
        SEC,
        "The principle of least privilege says users should receive what?",
        [
            "Only the access needed to do their job",
            "Full admin rights for convenience",
            "Access to all systems after one year",
            "Shared accounts to reduce cost",
        ],
        0,
        "Least privilege limits access to the minimum necessary. It reduces the blast radius of mistakes and compromised accounts.",
    ),
    mc(
        "sec-technical-control",
        SEC,
        "Which of these is a technical (logical) control?",
        ["A firewall rule", "A written acceptable use policy", "A security awareness poster", "An org chart"],
        0,
        "Technical controls are implemented in systems, such as firewalls, access control lists, and encryption. Policies and training are administrative controls.",
    ),
    mc(
        "sec-nonrepudiation",
        SEC,
        "Which mechanism best provides non-repudiation?",
        ["A digital signature", "A symmetric session key", "A subnet mask", "A backup tape"],
        0,
        "Digital signatures use a private key so the signer cannot easily deny having signed. This supports authenticity and non-repudiation.",
    ),
    mc(
        "sec-zero-day",
        SEC,
        "What is a zero-day vulnerability?",
        [
            "A flaw with no official patch available yet",
            "A vulnerability discovered exactly at midnight",
            "A password that expires in one day",
            "A firewall with zero rules configured",
        ],
        0,
        "A zero-day is unknown to the vendor or unpatched when exploited. Defense in depth, monitoring, and rapid response help reduce exposure.",
    ),
    mc(
        "net-osi-layer3",
        NET,
        "IP addressing and routing occur at which OSI layer?",
        ["Network (Layer 3)", "Data link (Layer 2)", "Transport (Layer 4)", "Application (Layer 7)"],
        0,
        "Layer 3 is the network layer, where IP addressing and routing happen. Layer 2 handles local delivery, and Layer 4 handles TCP/UDP.",
    ),
    mc(
        "net-tcp-reliable",
        NET,
        "Which transport protocol is connection-oriented and provides reliable delivery?",
        ["TCP", "UDP", "ICMP", "ARP"],
        0,
        "TCP uses a handshake, sequence numbers, and acknowledgments for reliable delivery. UDP is connectionless and does not guarantee delivery.",
    ),
    mc(
        "net-port-443",
        NET,
        "Which service normally listens on TCP port 443?",
        ["HTTPS", "HTTP", "SSH", "SMTP"],
        0,
        "HTTPS uses port 443. HTTP uses 80, SSH uses 22, and SMTP uses 25.",
    ),
    mc(
        "net-port-22",
        NET,
        "Which service normally listens on TCP port 22?",
        ["SSH", "Telnet", "RDP", "DNS"],
        0,
        "SSH uses port 22. Telnet uses 23, RDP uses 3389, and DNS uses 53.",
    ),
    mc(
        "net-dns",
        NET,
        "What is the primary purpose of DNS?",
        [
            "Translate names, such as example.com, into IP addresses",
            "Assign IP addresses to hosts automatically",
            "Encrypt web traffic",
            "Route packets between networks",
        ],
        0,
        "DNS resolves names to IP addresses. DHCP assigns addresses, routing moves packets, and TLS encrypts traffic.",
    ),
    mc(
        "net-arp",
        NET,
        "What does ARP map on a local network?",
        ["IP addresses to MAC addresses", "Names to IP addresses", "Ports to services", "Public keys to users"],
        0,
        "ARP resolves an IPv4 address to a MAC address on the local segment. DNS resolves names, not MAC addresses.",
    ),
    mc(
        "net-udp",
        NET,
        "Which protocol is connectionless and often used where low latency matters more than guaranteed delivery?",
        ["UDP", "TCP", "TLS", "BGP"],
        0,
        "UDP is connectionless. It is used by DNS, DHCP, streaming, and many real-time services. TCP guarantees ordered, reliable delivery.",
    ),
    mc(
        "net-default-gateway",
        NET,
        "What is a default gateway used for?",
        [
            "Routing traffic from the local subnet to other networks",
            "Encrypting all local traffic",
            "Resolving domain names",
            "Filtering email spam",
        ],
        0,
        "The default gateway is the router address a host uses when the destination is outside its local subnet.",
    ),
    mc(
        "net-subnet-24",
        NET,
        "How many usable host addresses does an IPv4 /24 subnet provide?",
        ["254", "256", "255", "512"],
        0,
        "A /24 has 256 total addresses. Subtract the network and broadcast addresses to get 254 usable hosts.",
    ),
    mc(
        "net-nat",
        NET,
        "What does NAT do?",
        [
            "Translates private IP addresses to public addresses",
            "Assigns MAC addresses to new devices",
            "Encrypts DNS queries",
            "Blocks all inbound traffic",
        ],
        0,
        "Network Address Translation rewrites addresses as traffic passes a router, letting many private hosts share public IP space.",
    ),
]

QUESTIONS += [
    mc(
        "cry-symmetric",
        CRY,
        "What defines symmetric encryption?",
        [
            "The same key encrypts and decrypts",
            "A public key encrypts and a private key decrypts",
            "A hash is used instead of a key",
            "No key is required",
        ],
        0,
        "Symmetric algorithms such as AES use one shared secret key. They are fast but the key must be distributed securely.",
    ),
    mc(
        "cry-asymmetric",
        CRY,
        "In asymmetric encryption, which key does a sender use to encrypt a message to a recipient?",
        [
            "The recipient's public key",
            "The recipient's private key",
            "The sender's private key",
            "A shared password",
        ],
        0,
        "The sender encrypts with the recipient's public key. Only the matching private key can decrypt, so the private key must stay secret.",
    ),
    mc(
        "cry-hashing",
        CRY,
        "Which statement about cryptographic hashing is correct?",
        [
            "It is one-way and produces a fixed-length output",
            "It is reversible with the correct key",
            "It always produces a different length for each input",
            "It is the same as symmetric encryption",
        ],
        0,
        "Hashes are one-way functions with a fixed-size output. They are used for integrity checks and password storage, not for recovering plaintext.",
    ),
    mc(
        "cry-sha",
        CRY,
        "Which of these is a cryptographic hash algorithm?",
        ["SHA-256", "AES-256", "RSA-2048", "TLS 1.3"],
        0,
        "SHA-256 is a hash. AES is symmetric encryption, RSA is asymmetric, and TLS is a protocol that uses several primitives.",
    ),
    mc(
        "cry-salt",
        CRY,
        "Why is a unique salt added before hashing a password?",
        [
            "To defeat precomputed rainbow tables and make identical passwords hash differently",
            "To make the password shorter",
            "To encrypt the password so it can be reversed",
            "To allow the password to be emailed safely",
        ],
        0,
        "A per-user salt means the same password produces different hashes, so attackers cannot reuse precomputed tables across accounts.",
    ),
    mc(
        "cry-signature",
        CRY,
        "How is a digital signature created and verified?",
        [
            "Sign with the sender's private key, verify with the sender's public key",
            "Sign with the sender's public key, verify with the sender's private key",
            "Sign with a shared password, verify with the same password",
            "Sign with a hash only, with no keys",
        ],
        0,
        "A private-key signature can be verified by anyone with the corresponding public key. This proves integrity and supports non-repudiation.",
    ),
    mc(
        "cry-tls",
        CRY,
        "What does TLS primarily provide for a web connection?",
        [
            "Encryption in transit and authentication of the server",
            "Encryption of data at rest on the server",
            "Protection against SQL injection",
            "A guarantee that the website is trustworthy",
        ],
        0,
        "TLS encrypts traffic in transit and uses certificates to authenticate the server. It does not make the site's content or code safe.",
    ),
    mc(
        "cry-aes-keys",
        CRY,
        "Which key sizes are valid for AES?",
        ["128, 192, and 256 bits", "512, 1024, and 2048 bits", "Only 64 bits", "40 and 56 bits"],
        0,
        "AES supports 128-, 192-, and 256-bit keys. Larger keys raise the cost of brute force but do not fix poor key management.",
    ),
    mc(
        "cry-iv",
        CRY,
        "What is the purpose of an initialization vector (IV) in encryption?",
        [
            "To add uniqueness so identical plaintext does not produce identical ciphertext",
            "To act as a second secret key that must be hidden",
            "To hash the plaintext before encryption",
            "To compress the ciphertext",
        ],
        0,
        "An IV introduces uniqueness per encryption operation. It is usually public but must not be reused improperly with modes such as CBC or CTR.",
    ),
    mc(
        "cry-collision",
        CRY,
        "Why are MD5 and SHA-1 no longer recommended for security-sensitive hashing?",
        [
            "Practical collision attacks exist",
            "They use too much CPU",
            "They are reversible without a key",
            "They cannot handle text input",
        ],
        0,
        "Both have known collision weaknesses. Use SHA-256 or SHA-3 for integrity, and Argon2, bcrypt, or scrypt for passwords.",
    ),
    mc(
        "auth-mfa",
        AUTH,
        "Which set correctly lists the three common authentication factor types?",
        [
            "Something you know, something you have, something you are",
            "Username, password, and email",
            "Firewall, antivirus, and VPN",
            "Read, write, and execute",
        ],
        0,
        "MFA combines factors from different categories: knowledge, possession, and inherence (biometrics). Two passwords are not MFA.",
    ),
    mc(
        "auth-password-storage",
        AUTH,
        "What is the best way to store user passwords?",
        [
            "A salted hash from a slow password-hashing function",
            "Reversible AES encryption with a shared key",
            "Plain text in a protected database",
            "A fast unsalted SHA-256 hash",
        ],
        0,
        "Use a unique salt and a deliberately slow function such as Argon2, bcrypt, or scrypt. Encryption is reversible and plain text is never acceptable.",
    ),
    mc(
        "auth-rbac",
        AUTH,
        "How does role-based access control (RBAC) assign permissions?",
        [
            "Permissions are grouped into roles, and users are assigned roles",
            "Every user gets permissions individually from the firewall",
            "Permissions are based only on the time of day",
            "All users share one administrator role",
        ],
        0,
        "RBAC maps users to roles and roles to permissions. It simplifies administration and supports least privilege and separation of duties.",
    ),
    mc(
        "auth-separation-duties",
        AUTH,
        "What does separation of duties prevent?",
        [
            "One person from having enough control to commit and conceal a harmful act",
            "Users from ever changing their passwords",
            "Encryption from being used on servers",
            "Logs from being centralized",
        ],
        0,
        "Splitting sensitive tasks among people reduces fraud and error. For example, the person who creates a payment is not the one who approves it.",
    ),
    mc(
        "auth-sso",
        AUTH,
        "What is single sign-on (SSO)?",
        [
            "One authentication lets a user access multiple applications",
            "One password is shared by all employees",
            "A user must log in separately to every application",
            "A firewall rule that allows one IP address",
        ],
        0,
        "SSO centralizes authentication through a trusted identity provider. It improves usability but makes protecting the primary account critical.",
    ),
    mc(
        "auth-kerberos",
        AUTH,
        "What does Kerberos issue to a user after initial authentication?",
        ["A ticket-granting ticket (TGT)", "A salted password hash", "A self-signed TLS certificate", "A MAC address"],
        0,
        "Kerberos uses tickets, starting with the TGT from the KDC. The client uses it to request service tickets without resending the password.",
    ),
    mc(
        "auth-lockout",
        AUTH,
        "Which attack does an account lockout policy most directly mitigate?",
        ["Online password brute forcing", "SQL injection", "Cross-site scripting", "Disk failure"],
        0,
        "Lockouts or rate limits slow repeated login guesses. They must be balanced against denial-of-service risk from locking real users out.",
    ),
    mc(
        "auth-priv-esc",
        AUTH,
        "What is privilege escalation?",
        [
            "Gaining a higher level of access than authorized",
            "Changing a password at the normal prompt",
            "Logging out of all sessions",
            "Encrypting a hard drive",
        ],
        0,
        "Vertical escalation moves to a more powerful account; horizontal escalation accesses another user's resources at the same level.",
    ),
    mc(
        "auth-aaa",
        AUTH,
        "What do the three A's in AAA stand for?",
        [
            "Authentication, Authorization, Accounting",
            "Audit, Access, Availability",
            "Authentication, Anonymity, Authorization",
            "Analysis, Alerting, Archiving",
        ],
        0,
        "Authentication proves identity, authorization decides what is allowed, and accounting logs activity for audit and billing.",
    ),
    mc(
        "auth-authn-vs-authz",
        AUTH,
        "What is the difference between authentication and authorization?",
        [
            "Authentication proves who you are; authorization decides what you may do",
            "Authentication decides what you may do; authorization proves who you are",
            "They are the same thing",
            "Authorization only applies to passwords",
        ],
        0,
        "Authentication verifies identity. Authorization enforces permissions after identity is established. Both are required for sound access control.",
    ),
]

QUESTIONS += [
    mc(
        "web-sqli",
        WEB,
        "What is the most effective defense against SQL injection?",
        [
            "Use parameterized queries or prepared statements",
            "Hide the database error messages",
            "Use only uppercase SQL keywords",
            "Store the database password in the web page source",
        ],
        0,
        "Parameterized queries keep data separate from SQL code. Input validation and least-privilege database accounts add defense in depth.",
    ),
    mc(
        "web-xss",
        WEB,
        "Which control best mitigates cross-site scripting (XSS)?",
        [
            "Context-aware output encoding and a restrictive content security policy",
            "Encrypting the database",
            "Using HTTP instead of HTTPS",
            "Disabling JavaScript for administrators only",
        ],
        0,
        "XSS happens when untrusted input is rendered as executable markup. Encode output for its context and use CSP to limit script sources.",
    ),
    mc(
        "web-csrf",
        WEB,
        "How is cross-site request forgery (CSRF) typically prevented?",
        [
            "Anti-CSRF tokens and cookies with the SameSite attribute",
            "Hashing the user's password again",
            "Storing session IDs in the URL",
            "Allowing all cross-origin requests",
        ],
        0,
        "CSRF abuses a victim's existing session. Tokens prove the request came from the real app, and SameSite cookies limit cross-site sends.",
    ),
    mc(
        "web-idor",
        WEB,
        "A user changes a URL from /invoice/101 to /invoice/102 and sees another customer's bill. What is this?",
        ["Insecure direct object reference (IDOR)", "SQL injection", "A buffer overflow", "A SYN flood"],
        0,
        "IDOR is a broken access control flaw. The server must check that the authenticated user is authorized for the requested object.",
    ),
    mc(
        "web-owasp",
        WEB,
        "What is the OWASP Top 10?",
        [
            "A widely used awareness list of common web application security risks",
            "The ten strongest passwords allowed by a server",
            "A list of the ten best firewalls",
            "A ranking of programming languages by speed",
        ],
        0,
        "The OWASP Top 10 highlights categories such as broken access control, injection, and security misconfiguration. It is awareness guidance, not a complete standard.",
    ),
    mc(
        "web-command-injection",
        WEB,
        "What best prevents OS command injection?",
        [
            "Avoid passing user input to a shell; use safe APIs and strict allowlists",
            "Run every command as root",
            "Concatenate input into a shell string carefully",
            "Disable logging",
        ],
        0,
        "Command injection occurs when untrusted data reaches a shell. Prefer APIs that do not invoke a shell and validate input against strict allowlists.",
    ),
    mc(
        "web-https",
        WEB,
        "What does HTTPS protect?",
        ["Data in transit between the client and server", "Data at rest on the server", "The server's source code", "The database from SQL injection"],
        0,
        "HTTPS encrypts the connection, protecting confidentiality and integrity in transit. It does not secure stored data or fix vulnerable code.",
    ),
    mc(
        "web-misconfig",
        WEB,
        "Which is an example of security misconfiguration?",
        [
            "Leaving default administrator credentials enabled",
            "Using parameterized SQL queries",
            "Enabling multi-factor authentication",
            "Applying vendor security patches",
        ],
        0,
        "Default accounts, verbose errors, open cloud buckets, and unnecessary features are common misconfigurations that attackers check first.",
    ),
    mc(
        "web-ssrf",
        WEB,
        "What is server-side request forgery (SSRF)?",
        [
            "Tricking the server into making requests to attacker-chosen destinations",
            "Forging a user's password reset email",
            "Sending too many packets to a server",
            "Stealing a session cookie with JavaScript",
        ],
        0,
        "SSRF can reach internal services, cloud metadata, or localhost. Validate and allowlist destinations, block link-local ranges, and isolate networks.",
    ),
    mc(
        "web-clickjacking",
        WEB,
        "Which headers help prevent clickjacking?",
        [
            "X-Frame-Options and CSP frame-ancestors",
            "Content-Type and Content-Length",
            "Accept-Encoding and Host",
            "Set-Cookie and Location",
        ],
        0,
        "Clickjacking overlays invisible frames to trick clicks. Frame protections tell browsers whether the page may be embedded.",
    ),
    mc(
        "sys-ransomware",
        SYS,
        "Which malware encrypts files and demands payment for the decryption key?",
        ["Ransomware", "Adware", "A logic bomb", "A rootkit"],
        0,
        "Ransomware denies access to data, often after stealing it. Offline, tested backups and rapid containment are critical defenses.",
    ),
    mc(
        "sys-worm",
        SYS,
        "How does a worm differ from a traditional virus?",
        [
            "A worm self-propagates across networks without needing a host file",
            "A worm only affects web browsers",
            "A worm requires a user to open an email attachment",
            "A worm cannot spread automatically",
        ],
        0,
        "Worms spread on their own, often exploiting network services. Viruses typically need a host file and some user action to propagate.",
    ),
    mc(
        "sys-trojan",
        SYS,
        "What is a Trojan?",
        [
            "Malware disguised as legitimate software",
            "A self-propagating network worm",
            "A hardware firewall",
            "A type of encryption key",
        ],
        0,
        "Trojans rely on deception, such as a fake installer or game. Users install them believing they are safe.",
    ),
    mc(
        "sys-patching",
        SYS,
        "Why is timely patching important?",
        [
            "It removes known vulnerabilities that attackers can exploit",
            "It makes every application faster",
            "It replaces the need for authentication",
            "It guarantees no future breach",
        ],
        0,
        "Most attacks use known flaws. A risk-based patch cadence, especially for internet-facing systems, sharply reduces exposure.",
    ),
    mc(
        "sys-edr",
        SYS,
        "What does endpoint detection and response (EDR) add beyond traditional antivirus?",
        [
            "Continuous behavior monitoring, telemetry, and response actions",
            "Only signature-based scanning of email",
            "A physical lock for the computer case",
            "Automatic password sharing",
        ],
        0,
        "EDR watches process and network behavior, records telemetry, and can isolate or investigate a host. It complements signature-based antivirus.",
    ),
    mc(
        "sys-service-account",
        SYS,
        "A web service runs as a dedicated low-privilege account. Which principle does this follow?",
        ["Least privilege", "Availability", "Non-repudiation", "Defense in breadth"],
        0,
        "If the service is compromised, a low-privilege account limits what the attacker can do. Service accounts should have only necessary rights.",
    ),
    mc(
        "sys-backup-321",
        SYS,
        "What does the 3-2-1 backup rule recommend?",
        [
            "Three copies, on two media types, with one copy offsite",
            "Three passwords, two users, one administrator",
            "Three servers, two firewalls, one router",
            "Three scans, two patches, one reboot",
        ],
        0,
        "Keep multiple copies, use different media, and store one offsite or offline. Test restores, because an untested backup is only a hope.",
    ),
    mc(
        "sys-rootkit",
        SYS,
        "What is a rootkit designed to do?",
        [
            "Hide malicious activity and maintain privileged access",
            "Speed up the operating system",
            "Encrypt all network traffic",
            "Manage printer queues",
        ],
        0,
        "Rootkits conceal files, processes, or kernel changes. Detection can require offline scanning or reimaging the system.",
    ),
    mc(
        "sys-buffer-overflow",
        SYS,
        "Why is a buffer overflow dangerous?",
        [
            "It can corrupt memory and potentially allow code execution",
            "It only affects the display resolution",
            "It always causes a harmless warning",
            "It only works on encrypted files",
        ],
        0,
        "Writing past a buffer can overwrite control data such as return addresses. Safe languages, bounds checks, and compiler protections reduce risk.",
    ),
    mc(
        "sys-hardening",
        SYS,
        "Which action is part of system hardening?",
        [
            "Disabling unused services and changing default credentials",
            "Installing every optional service",
            "Sharing local administrator accounts",
            "Turning off all logging to save space",
        ],
        0,
        "Hardening reduces attack surface: remove unnecessary software, close unused ports, enforce least privilege, and keep logs.",
    ),
]

QUESTIONS += [
    mc(
        "def-ids-ips",
        DEF,
        "What is the main difference between an IDS and an IPS?",
        [
            "An IPS can block traffic inline; an IDS primarily detects and alerts",
            "An IDS encrypts traffic; an IPS decrypts it",
            "An IDS is hardware only; an IPS is software only",
            "There is no difference",
        ],
        0,
        "An intrusion detection system watches and alerts. An intrusion prevention system sits inline and can drop or reset malicious traffic.",
    ),
    mc(
        "def-siem",
        DEF,
        "What is a SIEM used for?",
        [
            "Collecting and correlating logs and alerts from many sources",
            "Storing only antivirus signatures",
            "Assigning IP addresses to endpoints",
            "Encrypting backup tapes",
        ],
        0,
        "A security information and event management system centralizes telemetry and helps analysts detect patterns across systems.",
    ),
    mc(
        "def-dmz",
        DEF,
        "Why place public-facing servers in a DMZ?",
        [
            "To isolate them from the internal network if they are compromised",
            "To give them faster internet access",
            "To avoid the need for patching",
            "To hide them from legitimate users",
        ],
        0,
        "A DMZ is a segmented zone for internet-facing services. Firewall rules limit how far an attacker can move if a public server falls.",
    ),
    mc(
        "def-segmentation",
        DEF,
        "How does network segmentation improve security?",
        [
            "It limits lateral movement between zones",
            "It removes the need for authentication",
            "It makes every host a domain controller",
            "It prevents all malware from existing",
        ],
        0,
        "Segmentation divides networks so a compromise in one area does not grant free access to everything else. Apply least-privilege firewall rules between zones.",
    ),
    mc(
        "def-vpn",
        DEF,
        "What does a VPN provide?",
        [
            "An encrypted tunnel between a client and a network",
            "A guarantee that the remote endpoint is malware-free",
            "Automatic patching of the client",
            "A replacement for user authentication",
        ],
        0,
        "A VPN protects traffic in transit and can extend a private network. It does not make the connected device trustworthy or patch it.",
    ),
    mc(
        "def-zero-trust",
        DEF,
        "What is the core idea of zero trust?",
        [
            "Never trust implicitly; verify every request based on identity and context",
            "Trust everything inside the firewall",
            "Remove all firewalls and rely on passwords",
            "Only trust users who work in the office",
        ],
        0,
        "Zero trust assumes the network may be hostile. Each access request is authenticated, authorized, and evaluated using context and least privilege.",
    ),
    mc(
        "def-honeypot",
        DEF,
        "What is a honeypot?",
        [
            "A decoy system used to attract and observe attackers",
            "A backup server used during an outage",
            "A tool that automatically patches systems",
            "A type of encrypted USB drive",
        ],
        0,
        "Honeypots gather intelligence on attacker behavior and can raise early warnings. They must be isolated so they cannot be used to pivot.",
    ),
    mc(
        "def-stateful-firewall",
        DEF,
        "What advantage does a stateful firewall have over a stateless one?",
        [
            "It tracks connection state and can allow return traffic intelligently",
            "It encrypts all packets end to end",
            "It replaces antivirus software",
            "It assigns MAC addresses",
        ],
        0,
        "Stateful firewalls maintain a connection table, so replies to allowed outbound sessions can be permitted without broad inbound rules.",
    ),
    mc(
        "def-vlan",
        DEF,
        "What is a VLAN?",
        [
            "A logical network segment created on switches",
            "A physical cable standard",
            "A type of encryption algorithm",
            "A cloud billing model",
        ],
        0,
        "VLANs separate traffic logically, even on shared hardware. They are not a security boundary by themselves unless routing and firewall rules enforce it.",
    ),
    mc(
        "def-egress",
        DEF,
        "Why is outbound (egress) filtering useful?",
        [
            "It can block command-and-control traffic and data exfiltration",
            "It speeds up inbound web requests",
            "It eliminates the need for inbound rules",
            "It encrypts DNS by default",
        ],
        0,
        "Attackers often need outbound connections for control or theft. Restricting egress to known destinations can disrupt them and surface anomalies.",
    ),
    mc(
        "ir-phases",
        IR,
        "Which is the correct general order of the incident response lifecycle?",
        [
            "Preparation, identification, containment, eradication, recovery, lessons learned",
            "Recovery, eradication, preparation, identification, containment",
            "Containment, preparation, lessons learned, recovery, identification",
            "Identification, recovery, containment, eradication, preparation",
        ],
        0,
        "Preparation comes first. After detecting and identifying an incident, contain it, remove the cause, recover, then review lessons learned.",
    ),
    mc(
        "ir-containment",
        IR,
        "Immediately after identifying and scoping an active incident, what is usually the next priority?",
        ["Containment to limit spread and damage", "Deleting all logs", "Paying any ransom", "Publishing a press release"],
        0,
        "Containment stops the bleeding. Short-term actions include isolating hosts, disabling accounts, and blocking malicious infrastructure.",
    ),
    mc(
        "ir-chain-of-custody",
        IR,
        "What is the purpose of a chain of custody?",
        [
            "To document who handled evidence, when, and how to preserve its integrity",
            "To list all employees with admin access",
            "To record firewall rule changes",
            "To track software licenses",
        ],
        0,
        "A documented chain of custody shows evidence was not altered or mishandled, which matters for investigations and legal proceedings.",
    ),
    mc(
        "ir-volatility",
        IR,
        "When collecting forensic evidence, which is generally most volatile and should be captured first?",
        ["Memory and running process state", "Files on a powered-off disk", "Printed backups", "Archived tapes in a vault"],
        0,
        "Volatile data such as RAM, network connections, and running processes disappears on shutdown. Capture it before powering systems down when safe.",
    ),
    mc(
        "ir-write-blocker",
        IR,
        "Why use a write blocker when imaging a disk?",
        [
            "To prevent changes to the original evidence during acquisition",
            "To make the disk spin faster",
            "To encrypt the disk automatically",
            "To bypass file permissions",
        ],
        0,
        "A write blocker allows reads while preventing writes. Analysts work on verified copies and hash the image to show integrity.",
    ),
    mc(
        "ir-eradication",
        IR,
        "What happens during the eradication phase?",
        [
            "The root cause and malicious artifacts are removed",
            "The incident is first detected",
            "Backups are destroyed",
            "The final report is written",
        ],
        0,
        "Eradication removes malware, closes the entry point, and fixes the underlying weakness before recovery begins.",
    ),
    mc(
        "ir-lessons-learned",
        IR,
        "When should a lessons-learned review occur?",
        [
            "After recovery, once the incident is resolved",
            "Before the incident is identified",
            "Only if law enforcement requests it",
            "Before containment starts",
        ],
        0,
        "A post-incident review captures what worked, what failed, and concrete improvements to people, process, and technology.",
    ),
    mc(
        "ir-hash-evidence",
        IR,
        "Why hash a forensic image?",
        [
            "To verify the copy matches the original and was not altered",
            "To compress the image to save space",
            "To decrypt the disk",
            "To assign an IP address to the evidence",
        ],
        0,
        "Matching cryptographic hashes demonstrate integrity. Record the hash values and keep them with the evidence documentation.",
    ),
    mc(
        "ir-tabletop",
        IR,
        "What is a tabletop exercise?",
        [
            "A discussion-based rehearsal of incident response roles and decisions",
            "A physical test of server rack strength",
            "A penetration test of a web application",
            "A backup restore drill only",
        ],
        0,
        "Tabletops walk a team through a scenario without touching production. They reveal communication gaps, unclear roles, and missing playbooks.",
    ),
    mc(
        "ir-isolation",
        IR,
        "Which action is a containment measure for a compromised workstation?",
        [
            "Isolate it from the network while preserving evidence",
            "Reimage it before collecting any logs",
            "Share its admin password with the team",
            "Connect it to the production database to test",
        ],
        0,
        "Network isolation limits spread. Preserve volatile data and logs first when the situation allows, then remove and rebuild as needed.",
    ),
]

QUESTIONS += [
    mc(
        "grc-risk-assessment",
        GRC,
        "What is the main goal of a risk assessment?",
        [
            "Identify, analyze, and prioritize risks so controls can be chosen",
            "Eliminate every possible risk",
            "Assign blame for past incidents",
            "Replace all technical controls with policies",
        ],
        0,
        "Risk assessment estimates likelihood and impact, then compares risk to tolerance. It guides where to spend limited security resources.",
    ),
    mc(
        "grc-nist-csf",
        GRC,
        "Which set lists the five core functions of the NIST Cybersecurity Framework?",
        [
            "Identify, Protect, Detect, Respond, Recover",
            "Plan, Build, Test, Ship, Retire",
            "Prevent, Patch, Scan, Block, Report",
            "Authenticate, Authorize, Audit, Alert, Archive",
        ],
        0,
        "The NIST CSF organizes outcomes into Identify, Protect, Detect, Respond, and Recover. Version 2.0 adds Govern as a function.",
    ),
    mc(
        "grc-iso-27001",
        GRC,
        "What does ISO/IEC 27001 primarily specify?",
        [
            "Requirements for an information security management system",
            "The exact firewall rules every company must use",
            "A programming language for secure code",
            "A list of approved password lengths only",
        ],
        0,
        "ISO 27001 is an international standard for establishing, operating, and improving an ISMS through risk management and controls.",
    ),
    mc(
        "grc-hipaa",
        GRC,
        "Which regulation applies to protected health information in the United States?",
        ["HIPAA", "GDPR", "PCI DSS", "SOX"],
        0,
        "HIPAA governs the privacy and security of protected health information. GDPR is EU data protection, PCI DSS covers card data, and SOX covers financial reporting.",
    ),
    mc(
        "grc-gdpr",
        GRC,
        "What is the main focus of the GDPR?",
        [
            "Protecting personal data and privacy of individuals in the EU",
            "Securing credit card transactions worldwide",
            "Regulating healthcare billing in the US",
            "Standardizing firewall vendors",
        ],
        0,
        "The GDPR sets rules for processing personal data and grants rights to data subjects. It can apply to organizations outside the EU.",
    ),
    mc(
        "grc-policy",
        GRC,
        "What is the role of a security policy?",
        [
            "State management's rules and expectations for protecting assets",
            "Configure a firewall automatically",
            "Replace employee training",
            "Guarantee technical compliance",
        ],
        0,
        "Policies set direction and mandatory requirements. Standards, procedures, and guidelines translate policy into specifics and daily practice.",
    ),
    mc(
        "grc-awareness",
        GRC,
        "Why is security awareness training important?",
        [
            "It reduces the chance that users fall for phishing and risky behavior",
            "It removes the need for technical controls",
            "It guarantees no account will ever be compromised",
            "It replaces incident response planning",
        ],
        0,
        "People are a major attack path. Regular, relevant training and simulated phishing build judgment and reporting habits.",
    ),
    mc(
        "grc-bcp-dr",
        GRC,
        "What is the difference between business continuity and disaster recovery?",
        [
            "Continuity keeps critical business functions running; recovery restores IT systems after disruption",
            "Continuity restores backups; recovery writes policies",
            "They are identical terms",
            "Recovery only applies to physical security",
        ],
        0,
        "BCP focuses on keeping the business operating during disruption. DR focuses on restoring technology and data. Both depend on tested plans.",
    ),
    mc(
        "grc-audit",
        GRC,
        "What is the purpose of a security audit?",
        [
            "To verify that controls exist and work as intended",
            "To install patches on all servers",
            "To design a new network",
            "To replace risk assessment permanently",
        ],
        0,
        "Audits gather evidence against a standard or policy. Findings drive remediation, and repeat audits confirm improvements.",
    ),
    mc(
        "grc-compliance-not-security",
        GRC,
        "Why is compliance not the same as security?",
        [
            "A system can meet a checklist yet still be exposed to real threats",
            "Compliance always guarantees no breach",
            "Security only matters for regulated companies",
            "Audits make technical controls unnecessary",
        ],
        0,
        "Compliance is a baseline, not a guarantee. Security requires ongoing risk-based work, testing, and adaptation to new threats.",
    ),
]

STUDY = {
    SEC: """CIA TRIAD
  Confidentiality - only authorized parties can read the data.
    Controls: encryption, access control, least privilege, data classification.
  Integrity - data is accurate and has not been altered improperly.
    Controls: hashing, digital signatures, version control, change management.
  Availability - systems and data are usable when needed.
    Controls: redundancy, backups, monitoring, DDoS protection, capacity planning.

CORE TERMS
  Asset      something valuable (data, systems, reputation).
  Threat     a potential cause of harm (attacker, malware, fire, mistake).
  Vulnerability  a weakness that could be exploited.
  Risk       likelihood x impact of a threat exploiting a vulnerability.
  Control    a safeguard that reduces risk.

CONTROL TYPES
  Preventive  stops an event (firewall, lock, MFA).
  Detective   finds an event (IDS, logs, audit).
  Corrective  fixes or limits damage (backups, patching, IR).
  Administrative  policies, training, procedures.
  Technical   implemented in systems (ACLs, encryption).
  Physical    locks, guards, cameras.

KEY PRINCIPLES
  Defense in depth - layer controls so one failure is not fatal.
  Least privilege - minimum access needed for the job.
  Separation of duties - no single person controls a whole sensitive process.
  Fail secure - on failure, default to denying access.
  Non-repudiation - actions can be proven (digital signatures, audit logs).

RISK HANDLING
  Avoid, mitigate/reduce, transfer (insurance), or accept.
  Residual risk is what remains after controls are applied.""",
    NET: """OSI MODEL (top to bottom)
  7 Application  HTTP, DNS, SMTP, SSH (user services)
  6 Presentation TLS, encoding, compression
  5 Session      session setup and teardown
  4 Transport    TCP, UDP (ports, reliability)
  3 Network      IP, ICMP, routing (logical addressing)
  2 Data link    Ethernet, ARP, MAC (local delivery)
  1 Physical     cables, radio, signaling

TCP vs UDP
  TCP: connection-oriented, handshake, ordered, retransmits, good for web/email.
  UDP: connectionless, no delivery guarantee, low overhead, good for DNS/DHCP/streaming.

COMMON PORTS
  22 SSH | 23 Telnet (insecure) | 25 SMTP | 53 DNS | 67/68 DHCP
  80 HTTP | 123 NTP | 389 LDAP | 443 HTTPS | 445 SMB | 3389 RDP

CORE PROTOCOLS
  DNS   resolves names to IP addresses.
  DHCP  assigns IP configuration automatically.
  ARP   maps IPv4 addresses to MAC addresses on the local segment.
  NAT   rewrites private addresses to public addresses.
  ICMP  diagnostics (ping, traceroute); can be abused for tunneling/recon.

ADDRESSING
  IPv4 /24 = 256 addresses, 254 usable (network and broadcast reserved).
  Private ranges: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.
  Default gateway = router used for destinations outside the local subnet.

NETWORK ATTACKS
  Sniffing, spoofing, on-path (MITM), ARP poisoning, DNS poisoning,
  DoS/DDoS, port scanning, VLAN hopping, rogue DHCP.""",
    CRY: """SYMMETRIC ENCRYPTION
  One shared secret key encrypts and decrypts. Fast; good for bulk data.
  Examples: AES (128/192/256-bit keys), ChaCha20.
  Challenge: secure key distribution and rotation.

ASYMMETRIC ENCRYPTION
  Public/private key pair. Slow; used for key exchange and signatures.
  Examples: RSA, ECC/ECDSA.
  Encrypt to a recipient: use their public key; only their private key decrypts.
  Sign: use your private key; others verify with your public key.

HASHING
  One-way, fixed-length output used for integrity and password storage.
  Examples: SHA-256, SHA-3.
  Salting: unique random value per password, defeats precomputed rainbow tables.
  Password KDFs: Argon2, bcrypt, scrypt (deliberately slow).
  MD5 and SHA-1 have collision weaknesses; do not use for security.

TLS AND PKI
  TLS provides encryption in transit + server authentication via certificates.
  A certificate binds a public key to an identity, signed by a trusted CA.
  Perfect forward secrecy uses ephemeral key exchange so stolen long-term keys
  cannot decrypt past sessions.

OTHER CONCEPTS
  IV/nonce: adds uniqueness; not usually secret, must not be reused wrongly.
  Digital signature: integrity + authenticity + non-repudiation.
  Key management is often the weakest link: protect, rotate, revoke.
  Do not invent your own crypto; use vetted libraries and protocols.""",
    AUTH: """AUTHENTICATION vs AUTHORIZATION
  Authentication (AuthN): prove who you are.
  Authorization (AuthZ): decide what you may access or do.
  Accounting: record what happened for audit and detection.

FACTORS AND MFA
  Something you know (password, PIN).
  Something you have (token, phone, smart card).
  Something you are (fingerprint, face).
  MFA requires factors from different categories. Two passwords are not MFA.

PASSWORDS AND SESSIONS
  Store salted hashes from a slow KDF (Argon2/bcrypt/scrypt), never plaintext.
  Enforce sensible length and block breached passwords; prefer passphrases.
  Rate-limit or lock accounts to slow brute force, balancing DoS risk.
  Use secure, HttpOnly, SameSite cookies and expire sessions properly.

ACCESS MODELS
  DAC - owner decides access.
  MAC - system labels/clearances decide (e.g., mandatory controls).
  RBAC - permissions grouped into roles; users get roles.
  ABAC - decisions based on attributes (user, resource, context).

KEY PRACTICES
  Least privilege, separation of duties, need-to-know.
  SSO centralizes login through an identity provider.
  Kerberos uses tickets, starting with a ticket-granting ticket (TGT).
  Monitor for privilege escalation, dormant accounts, and excessive rights.""",
    WEB: """OWASP TOP 10 (2021) THEMES
  Broken access control, cryptographic failures, injection, insecure design,
  security misconfiguration, vulnerable components, authentication failures,
  software/data integrity failures, logging/monitoring failures, SSRF.

COMMON FLAWS AND FIXES
  SQL injection - untrusted input becomes SQL.
    Fix: parameterized queries/prepared statements, least-privilege DB accounts.
  XSS - untrusted input becomes executable script.
    Fix: context-aware output encoding, CSP, avoid unsafe DOM APIs.
  CSRF - attacker rides a victim's session.
    Fix: anti-CSRF tokens, SameSite cookies, check Origin/Referer.
  IDOR/broken access control - changing an ID exposes another user's object.
    Fix: enforce authorization on every request, server-side.
  SSRF - server is tricked into requesting attacker-chosen URLs.
    Fix: allowlists, block internal/link-local ranges, network isolation.
  Command injection - input reaches a shell.
    Fix: avoid shells, use safe APIs, strict allowlists.
  Clickjacking - invisible frames trick clicks.
    Fix: X-Frame-Options, CSP frame-ancestors.

DEFENSE THEMES
  Validate input, encode output, parameterize queries, enforce authz server-side.
  Use HTTPS everywhere, secure headers, dependency scanning, and secure defaults.
  Log security events without recording secrets; test with threat modeling.""",
    SYS: """MALWARE TYPES
  Virus      needs a host file and often user action.
  Worm       self-propagates across networks.
  Trojan     disguised as legitimate software.
  Ransomware encrypts/steals data and demands payment.
  Rootkit    hides activity, often with kernel-level access.
  Spyware/keylogger  steals data or input.
  Logic bomb triggers on a condition or date.

HARDENING
  Remove unused software/services, close unused ports, change defaults.
  Apply least privilege to users and service accounts.
  Enable host firewalls, disk encryption, screen locks, and secure boot.
  Keep secure, centralized logs and monitor them.

PATCH AND VULNERABILITY MANAGEMENT
  Inventory assets, scan for known vulnerabilities, prioritize by risk.
  Patch internet-facing and critical systems first; test before wide rollout.
  Track exceptions with owners and expiry dates.

ENDPOINT AND RECOVERY
  Antivirus is signature-based; EDR adds behavior monitoring and response.
  Backups: 3 copies, 2 media types, 1 offsite/offline; test restores.
  Memory safety bugs (buffer overflows) can lead to code execution.
  Use compiler protections, bounds checks, and safe languages where possible.""",
    DEF: """DETECTION AND MONITORING
  IDS: detects and alerts (passive).
  IPS: inline and can block malicious traffic.
  SIEM: centralizes logs and correlates events across sources.
  EDR/XDR: endpoint/telemetry detection with response actions.
  Monitor authentication, DNS, egress, and unusual process behavior.

NETWORK ARCHITECTURE
  Firewall: filters traffic; stateful tracks connections.
  DMZ: isolates internet-facing services from the internal network.
  Segmentation: limits lateral movement; enforce with firewall rules.
  VLAN: logical switch segmentation (not a security boundary by itself).
  VPN: encrypted tunnel; does not make a device trustworthy.
  Proxy: intermediary for traffic inspection and control.
  Egress filtering: blocks command-and-control and data exfiltration.

ZERO TRUST AND DECOYS
  Never trust implicitly; verify identity and context for every request.
  Assume breach; use least privilege and continuous validation.
  Honeypots are isolated decoys that attract and reveal attackers.

DEFENSE IN DEPTH
  Combine preventive, detective, and corrective controls.
  Layer network, endpoint, identity, data, and human controls.""",
    IR: """INCIDENT RESPONSE LIFECYCLE
  1 Preparation - plans, roles, playbooks, tools, training, contacts.
  2 Identification - detect, validate, scope, and classify the incident.
  3 Containment - stop spread: isolate hosts, disable accounts, block IOCs.
  4 Eradication - remove malware, close the entry point, fix the cause.
  5 Recovery - restore systems safely, monitor closely, verify integrity.
  6 Lessons learned - review what worked and improve.

EVIDENCE HANDLING
  Chain of custody: document who handled evidence, when, and why.
  Order of volatility: memory/processes/network state before disk, then backups.
  Use write blockers; image disks; work on copies.
  Hash evidence and record hashes to prove integrity.
  Preserve logs; coordinate with legal/privacy teams early.

CONTAINMENT CHOICES
  Isolate a host, disable an account, block an IP/domain, segment a network.
  Balance stopping spread against preserving evidence and business continuity.

PREPAREDNESS
  Tabletop exercises test roles and decisions without production risk.
  Playbooks should cover ransomware, phishing, data loss, and insider threats.
  Communicate clearly; avoid speculation and protect sensitive details.""",
    GRC: """RISK MANAGEMENT
  Identify assets and threats, assess likelihood and impact, prioritize.
  Choose treatments: avoid, mitigate, transfer, accept; track residual risk.
  Review continuously as systems, threats, and regulations change.

FRAMEWORKS AND STANDARDS
  NIST Cybersecurity Framework: Identify, Protect, Detect, Respond, Recover
    (version 2.0 adds Govern).
  ISO/IEC 27001: requirements for an information security management system.
  CIS Controls: prioritized safeguards with implementation guidance.
  PCI DSS: payment card data security requirements.

LAWS AND REGULATIONS (EXAMPLES)
  HIPAA - US protected health information.
  GDPR - EU personal data and privacy rights.
  SOX - US financial reporting controls.
  FERPA - US education records.
  Always verify scope and current requirements for your organization.

GOVERNANCE DOCUMENTS
  Policy - management's mandatory rules and intent.
  Standard - specific mandatory requirements (e.g., AES-256).
  Procedure - step-by-step instructions.
  Guideline - recommended practice, not mandatory.

RESILIENCE AND OVERSIGHT
  BCP keeps critical business functions running; DR restores IT systems.
  Awareness training reduces phishing and risky behavior.
  Audits verify controls; findings drive remediation.
  Compliance is a baseline, not proof of security.""",
}

EXAM_OVERVIEW = """WHAT EXAMS TEND TO TEST
  Vocabulary and relationships: threat vs vulnerability vs risk, AuthN vs AuthZ.
  Scenario judgment: given a symptom, pick the best control or next step.
  Layer thinking: identity, endpoint, network, application, data, people.
  Tradeoffs: security vs usability, cost, and residual risk.

A FOUR-WEEK STUDY LOOP
  Week 1: Fundamentals, networking, and the CIA triad.
  Week 2: Cryptography, authentication, and access control.
  Week 3: Web/app security, systems, and network defense.
  Week 4: Incident response, forensics, governance, and mixed review.
  Daily: read one study guide, then run a category mastery test.
  Weekly: all-topics test and a short review of every missed explanation.

HANDS-ON LAB IDEAS (USE ONLY YOUR OWN LAB/SYSTEMS)
  Capture and inspect traffic with Wireshark on your own network.
  Scan a local virtual machine with nmap and review open ports.
  Build a deliberately vulnerable app (for example OWASP Juice Shop) locally
    and practice the OWASP Top 10 in a safe environment.
  Hash and verify a file; compare salted password hashing approaches.
  Write a one-page incident response playbook for a phishing scenario.
  Map a small home network and propose segmentation and egress rules.

TEST-TAKING TIPS
  Read the whole scenario; identify the asset, threat, and goal first.
  Eliminate answers with absolutes such as "always" or "never".
  Prefer least privilege, defense in depth, and verify-before-trust.
  If two answers seem right, choose the one that addresses the root cause.
  Watch for "FIRST" and "BEST" - they change the intended answer.

IMPORTANT
  Confirm your actual exam objectives with your instructor or certification
  provider. This trainer covers widely used concepts, not a specific exam dump."""

CONFIG = {
    "title": "Cybersecurity Mastery Trainer",
    "subtitle": "Concepts, exam prep, and scenarios until every question is correct.",
    "progress_file": os.path.expanduser("~/.cyber-mastery-progress.json"),
    "categories": CATEGORIES,
    "questions": QUESTIONS,
    "study": STUDY,
    "exam_overview": EXAM_OVERVIEW,
    "disclaimer": (
        "Study aid only, not affiliated with any certifying body. "
        "Verify course material and current standards (NIST, OWASP, vendor docs)."
    ),
}


if __name__ == "__main__":
    try:
        run_app(CONFIG)
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
