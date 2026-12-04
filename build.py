"""Generate README.md and cs-lab.sh (Bash + PowerShell polyglot menu viewer) from structured practicals."""

from pathlib import Path

PRACTICALS = [
    {
        "num": 0,
        "name": "Roadmap + Kali Linux setup",
        "tag": "",
        "sections": [
            (
                "Setup guide",
                """## 1. Our practical preparation roadmap
You have 12 practicals, and we'll prepare them in this order.
  No. | Practical                        | Main tool
  ----+----------------------------------+----------------
  2   | Port and service scanning        | Nmap
  3   | Vulnerability scanning           | OpenVAS / GVM
  4   | Password cracking                | John the Ripper
  5   | Firewall configuration           | UFW / iptables
  6   | Intrusion detection              | Snort
  7   | Encryption and decryption        | OpenSSL
  8   | Web application security testing | OWASP ZAP
  9   | SQL Injection                    | DVWA / SQL
  10  | Cross-Site Scripting             | DVWA / Browser
  11  | Secure coding practices          | Python
  12  | Digital signatures               | GPG
  13  | Network traffic analysis         | Wireshark

We'll use your own Kali machine and locally hosted vulnerable applications wherever possible. Never scan or attack systems without permission.

## 2. First, prepare Kali Linux
Before starting individual experiments, let's prepare your environment.

Step 1: Open Kali Linux
Open VMware and start your Kali Linux virtual machine.
Open the Terminal.
You should see something similar to:
    rahul@kali:~$

Step 2: Update Kali Linux
Run:
    sudo apt update
This updates the package list.
Then:
    sudo apt upgrade -y
This updates installed packages.

Step 3: Install the common tools
Run:
    sudo apt install -y \\
      nmap \\
      john \\
      ufw \\
      snort \\
      openssl \\
      gpg \\
      wireshark \\
      python3 \\
      python3-pip \\
      git \\
      curl \\
      wget

Some tools, particularly Snort and Wireshark, may ask configuration questions during installation.
For Wireshark, allow non-root users to capture packets if prompted.

Step 4: Verify installations
Run these commands individually:
    nmap --version
    john --version
    snort -V
    openssl version
    gpg --version
    wireshark --version
    python3 --version

If they display version information, the corresponding tools are installed.

Important practical exam tip:
Don't memorize only commands. Understand this pattern:
1. Install the tool.
2. Verify installation.
3. Prepare the input or target.
4. Execute the command.
5. Observe the output.
6. Explain the result.""",
            ),
        ],
    },
    {
        "num": 2,
        "name": "Introduction to Nmap",
        "tag": "Beginner friendly",
        "sections": [
            ("Aim", "Aim: To scan a system for open ports and identify running services using Nmap."),
            (
                "Guide (theory, steps, commands)",
                """What is Nmap?
Nmap stands for Network Mapper. It is a network scanning tool used to discover hosts, open ports, and services running on a network.

Installation:
    sudo apt install nmap -y

Perform the practical:
Step 1: Check your own machine's IP address.
    ip addr

Step 2: Scan your own machine.
    nmap 127.0.0.1
Here, 127.0.0.1 is the localhost address.

Step 3: Perform a service version scan.
    nmap -sV 127.0.0.1

Step 4: Scan specific ports.
    nmap -p 22,80,443 127.0.0.1

Understand the output:
  Output  | Meaning
  --------+-----------------------------
  PORT    | Port number
  STATE   | Open, closed, filtered
  SERVICE | Service associated with port
  VERSION | Detected service version""",
            ),
            (
                "What to tell your teacher",
                '"I used Nmap to scan my local system, identify open ports, and detect the services running on those ports. This helps administrators understand which network services are exposed."',
            ),
            (
                "Viva questions",
                """- What is Nmap?
- What is a port?
- What is the difference between TCP and UDP?
- What does -sV do?
- What is localhost?""",
            ),
        ],
    },
    {
        "num": 3,
        "name": "Vulnerability Scanning using OpenVAS",
        "tag": "Resource intensive",
        "sections": [
            ("Aim", "Aim: To identify security vulnerabilities in a system using OpenVAS."),
            (
                "Guide (theory, steps, commands)",
                """What is OpenVAS?
OpenVAS is a vulnerability scanning tool that checks systems for known security weaknesses, outdated software, and misconfigurations.
Its modern scanner is part of Greenbone Vulnerability Management (GVM).

Installation on Kali:
    sudo apt update
    sudo apt install gvm -y

Initialize its feeds and configuration:
    sudo gvm-setup
This can take a long time because vulnerability feeds need to be downloaded.

Check installation:
    sudo gvm-check-setup

Start the services:
    sudo gvm-start

Open the displayed web interface address, usually:
    https://127.0.0.1:9392
Log in using the credentials created during setup.

Perform the practical:
1. Open the Greenbone dashboard.
2. Go to Scans.
3. Create a new target (use your own lab machine or another authorized machine).
4. Create a scan task.
5. Start the scan and wait for completion.
6. Open the report and examine the vulnerabilities and severity levels.

Understand the results:
- Critical: Very serious vulnerability.
- High: Significant security risk.
- Medium: Moderate security risk.
- Low: Minor security issue.
- Log: Informational finding.""",
            ),
            (
                "What to tell your teacher",
                '"I installed OpenVAS and configured a vulnerability scan against an authorized lab target. It identified possible weaknesses and generated a report with severity levels so that administrators can prioritize security fixes."',
            ),
            (
                "Viva questions",
                """- What is vulnerability scanning?
- What is OpenVAS?
- What is CVE?
- What is CVSS?
- What is the difference between vulnerability scanning and penetration testing?""",
            ),
        ],
    },
    {
        "num": 4,
        "name": "Password cracking using John the Ripper",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To understand password security and test password hashes using John the Ripper."),
            (
                "Guide (theory, steps, commands)",
                """What is John the Ripper?
John the Ripper is a password auditing tool that tests password hashes against possible passwords.

Installation:
    sudo apt install john -y

Perform the practical:
Step 1: Create a sample password file.
    echo -n "hello123" > password.txt

Step 2: Generate its MD5 hash for this controlled demonstration.
    openssl passwd -1 -salt demo hello123
Copy the generated hash.

Step 3: Save the hash in a file.
    nano hash.txt
Paste the hash, then save using: Ctrl + O, Enter, Ctrl + X.

Step 4: Create a small wordlist.
    echo -e "password\\nhello123\\nadmin123\\nwelcome" > wordlist.txt

Step 5: Run John.
    john --format=md5crypt --wordlist=wordlist.txt hash.txt

Step 6: Display the recovered password.
    john --show --format=md5crypt hash.txt

What happened?
John tried passwords from the wordlist, hashed each candidate using the specified algorithm, and compared the result with the stored hash.""",
            ),
            (
                "What to tell your teacher",
                '"I generated a sample password hash and used John the Ripper with a wordlist to demonstrate password auditing. It shows why weak and commonly used passwords are vulnerable."',
            ),
            (
                "Viva questions",
                """- What is password hashing?
- What is a dictionary attack?
- What is a salt?
- What is the difference between encryption and hashing?
- Why should we avoid weak passwords?""",
            ),
        ],
    },
    {
        "num": 5,
        "name": "Firewall Configuration",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To configure a firewall to control incoming network traffic."),
            (
                "Guide (theory, steps, commands)",
                """What is a firewall?
A firewall is a security mechanism that monitors and controls incoming and outgoing network traffic according to predefined rules.

Installation:
    sudo apt install ufw -y

Perform the practical:
Step 1: Check firewall status.
    sudo ufw status

Step 2: Enable the firewall.
    sudo ufw enable

Step 3: Allow SSH traffic if you need remote SSH access.
    sudo ufw allow 22/tcp

Step 4: Block incoming traffic on port 8080.
    sudo ufw deny 8080/tcp

Step 5: Display firewall rules.
    sudo ufw status numbered

Step 6: Remove the test rule when finished.
    sudo ufw delete deny 8080/tcp""",
            ),
            (
                "What to tell your teacher",
                '"I configured UFW, a Linux firewall, to control incoming connections. I created a rule to block traffic on port 8080 and verified that the rule appeared in the firewall configuration."',
            ),
            (
                "Viva questions",
                """- What is a firewall?
- What is UFW?
- What is an inbound rule?
- What is an outbound rule?
- What is the difference between a firewall and antivirus?""",
            ),
        ],
    },
    {
        "num": 6,
        "name": "Intrusion Detection using Snort",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To detect suspicious network traffic using Snort."),
            (
                "Guide (theory, steps, commands)",
                """What is Snort?
Snort is an open-source Network Intrusion Detection and Prevention System (IDS/IPS).
It monitors network packets and identifies suspicious traffic using predefined rules.

Installation:
    sudo apt install snort -y

Perform the practical:
Step 1: Find your network interface.
    ip a
Look for an interface such as eth0 or ens33.

Step 2: Check the Snort version.
    snort -V

Step 3: Create a simple detection rule.
    sudo nano /etc/snort/rules/local.rules
Add:
    alert icmp any any -> any any (msg:"ICMP Traffic Detected"; sid:1000001; rev:1;)

Step 4: Test the configuration.
    sudo snort -T -c /etc/snort/snort.conf
Note: The exact configuration path and rule-loading options depend on the Snort version. Kali may install Snort 3, which uses a different configuration format from Snort 2. Check your version before running the detection test.

Concept:
The rule tells Snort to generate an alert when it detects ICMP traffic.""",
            ),
            (
                "What to tell your teacher",
                '"I configured Snort with a custom detection rule to identify ICMP traffic. When matching packets are observed, Snort generates an alert. This demonstrates basic network intrusion detection."',
            ),
            (
                "Viva questions",
                """- What is IDS?
- What is IPS?
- What is Snort?
- What is a detection rule?
- What is the difference between signature-based and anomaly-based detection?""",
            ),
        ],
    },
    {
        "num": 7,
        "name": "Encryption and Decryption using OpenSSL",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To encrypt and decrypt files using symmetric and asymmetric encryption."),
            (
                "Guide (theory, steps, commands)",
                """What is OpenSSL?
OpenSSL is a cryptographic toolkit used for encryption, decryption, hashing, and digital certificate operations.

Installation:
    sudo apt install openssl -y

Part A: Symmetric encryption
Symmetric encryption uses the same key to encrypt and decrypt data.

Step 1: Create a text file.
    echo "This is my secret message" > message.txt

Step 2: Encrypt the file.
    openssl enc -aes-256-cbc -salt -pbkdf2 -in message.txt -out message.enc
Enter a password when prompted.

Step 3: Decrypt the file.
    openssl enc -d -aes-256-cbc -pbkdf2 -in message.enc -out decrypted.txt
Enter the same password.

Step 4: Check the decrypted content.
    cat decrypted.txt
You should see:
    This is my secret message

Part B: Asymmetric encryption
Asymmetric encryption uses two keys:
- Public key: Used to encrypt data.
- Private key: Used to decrypt data.

Step 1: Generate a private key.
    openssl genpkey -algorithm RSA -out private.pem -pkeyopt rsa_keygen_bits:2048

Step 2: Extract the public key.
    openssl pkey -in private.pem -pubout -out public.pem

Step 3: Create a short message.
    echo "Hello Cybersecurity" > secret.txt

Step 4: Encrypt using the public key.
    openssl pkeyutl -encrypt -pubin -inkey public.pem -in secret.txt -out secret.enc

Step 5: Decrypt using the private key.
    openssl pkeyutl -decrypt -inkey private.pem -in secret.enc -out recovered.txt

Step 6: Verify.
    cat recovered.txt""",
            ),
            (
                "What to tell your teacher",
                '"I demonstrated symmetric encryption using AES, where the same password is used for encryption and decryption. I also demonstrated asymmetric encryption using RSA, where the public key encrypts the data and the private key decrypts it."',
            ),
            (
                "Viva questions",
                """- What is encryption?
- What is symmetric encryption?
- What is asymmetric encryption?
- What is AES?
- What is RSA?
- Which key is used for decryption in RSA?""",
            ),
        ],
    },
    {
        "num": 8,
        "name": "Web Application Security Testing using OWASP ZAP",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To identify security vulnerabilities in a web application using OWASP ZAP."),
            (
                "Guide (theory, steps, commands)",
                """What is OWASP ZAP?
OWASP ZAP (Zed Attack Proxy) is a web application security testing tool used to identify security weaknesses.

Installation:
    sudo apt install zaproxy -y
If the package isn't available, use the official ZAP installation method.

Perform the practical:
Step 1: Open ZAP.
    zaproxy

Step 2: Select a temporary session.
Step 3: Open your browser through ZAP's automated browser option.
Step 4: Enter a local application URL, for example:
    http://127.0.0.1:8080

Step 5: Browse the application so ZAP can observe the requests.
Step 6: Open the Alerts section.
Step 7: Examine the findings.
Common findings include:
- Missing security headers.
- Cookie security weaknesses.
- Information disclosure.
- Cross-site scripting indicators.
- SQL injection indicators.

Step 8: Generate a report.

Important: Passive scanning observes traffic. Active scanning sends test requests that may modify application data. Use active scanning only against your own intentionally vulnerable lab application.""",
            ),
            (
                "What to tell your teacher",
                '"I used OWASP ZAP as a proxy to inspect web application requests and responses. I analyzed the security alerts to identify potential vulnerabilities and understand how they can be fixed."',
            ),
            (
                "Viva questions",
                """- What is OWASP?
- What is ZAP?
- What is a proxy?
- What is passive scanning?
- What is active scanning?
- What is a security header?""",
            ),
        ],
    },
    {
        "num": 9,
        "name": "SQL Injection Attack",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To understand SQL injection vulnerabilities and demonstrate how they can be prevented."),
            (
                "Guide (theory, steps, commands)",
                """What is SQL Injection?
SQL Injection is a web application vulnerability in which an attacker manipulates database queries through untrusted user input.

Part A: Understand the vulnerability
Consider this SQL query:
    SELECT * FROM users
    WHERE username = 'admin'
    AND password = '12345';

Suppose an application directly combines user input with this query. An attacker might enter specially crafted SQL syntax to change the query's meaning.
For a controlled demonstration, use a local vulnerable application such as DVWA (Damn Vulnerable Web Application).

Part B: Set up DVWA
We will use Docker-free installation with your existing Kali environment, PHP and MariaDB/MySQL.

Install the required packages:
    sudo apt install apache2 mariadb-server php php-mysqli php-gd git -y

Start the services:
    sudo service apache2 start
    sudo service mariadb start

Download DVWA:
    cd /var/www/html
    sudo git clone https://github.com/digininja/DVWA.git

Set up the configuration:
    cd /var/www/html/DVWA/config
    sudo cp config.inc.php.dist config.inc.php
Set the appropriate database credentials in the configuration file and create the DVWA database and user.

Open:
    http://127.0.0.1/DVWA/
Follow the setup page to create the database.

Part C: Perform the demonstration
1. Log in to DVWA.
2. Set the security level to Low.
3. Open the SQL Injection section.
4. Examine how the application handles user input.
5. Test how input can change the database query and observe the results.

Part D: Prevention
Use parameterized queries instead of directly joining user input into SQL.
Python example:
    cursor.execute(
        "SELECT * FROM users WHERE username = %s",
        (username,)
    )""",
            ),
            (
                "What to tell your teacher",
                '"I demonstrated SQL injection using a deliberately vulnerable local application. I understood how unsafe user input can manipulate database queries and how parameterized queries prevent this vulnerability."',
            ),
            (
                "Viva questions",
                """- What is SQL Injection?
- What is a database?
- What is a query?
- What is a prepared statement?
- How can SQL Injection be prevented?""",
            ),
        ],
    },
    {
        "num": 10,
        "name": "Cross-Site Scripting (XSS)",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To understand XSS vulnerabilities and demonstrate their prevention."),
            (
                "Guide (theory, steps, commands)",
                """What is XSS?
Cross-Site Scripting is a web security vulnerability in which malicious JavaScript executes in another user's browser through an application that does not properly handle untrusted input.

Part A: Understand XSS
Suppose a website accepts a user's name and displays it. An unsafe application might directly insert the input into HTML.
For example, in a controlled local test:
    <script>alert('XSS Demonstration')</script>
If the application incorrectly handles the input, the browser may execute the JavaScript and display an alert.

Part B: Perform the practical
You can use the same DVWA installation from Practical 9.
1. Open DVWA.
2. Select DVWA Security and set the security level to Low.
3. Open the XSS (Reflected) section.
4. Enter your own test input and observe the browser response.
5. Understand whether the input is treated as text or executable HTML/JavaScript.
Only test in your local DVWA environment.

Part C: Prevention
Use proper output encoding.
Python example:
    import html

    user_input = "<script>alert('XSS')</script>"
    safe_output = html.escape(user_input)
    print(safe_output)

Output:
    &lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;

The browser displays the input as text rather than executing it as HTML.""",
            ),
            (
                "What to tell your teacher",
                '"I demonstrated reflected XSS using DVWA. I learned that improper handling of user input can cause JavaScript to execute in a victim\'s browser. Output encoding and safe handling of user input help prevent XSS."',
            ),
            (
                "Viva questions",
                """- What is XSS?
- What is JavaScript?
- What is reflected XSS?
- What is stored XSS?
- How can XSS be prevented?
- What is output encoding?""",
            ),
        ],
    },
    {
        "num": 11,
        "name": "Secure Coding Practices",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To implement secure coding practices in a programming project."),
            (
                "Guide (theory, steps, commands)",
                """What is secure coding?
Secure coding means writing programs in a way that reduces security vulnerabilities and protects sensitive information.
For this practical, we'll use Python (already available in Kali).

Perform the practical:
Step 1: Create a Python file.
    nano secure_app.py

Step 2: Write this code:
    import hashlib
    import re
    import html

    # Input validation
    username = input("Enter username: ")
    if not re.fullmatch(r"[a-zA-Z0-9_]{3,20}", username):
        print("Invalid username")
    else:
        print("Valid username")

    # Password hashing demonstration
    password = "MyPassword123"
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    print("Password Hash:", hashed_password)

    # Safe HTML output
    user_input = "<script>alert('XSS')</script>"
    safe_input = html.escape(user_input)
    print("Safe Output:", safe_input)

Step 3: Save and execute.
    python3 secure_app.py

Step 4: Enter different usernames.
Try:
    rahul123
Then try:
    rahul@123
Observe the validation results.

Important concepts:
  Secure coding practice  | Purpose
  ------------------------+-------------------------------------
  Input validation        | Reject invalid input
  Output encoding         | Prevent XSS
  Password hashing        | Avoid storing plain passwords
  Parameterized queries   | Prevent SQL injection
  Access control          | Restrict unauthorized users
  Error handling          | Avoid exposing sensitive information

Note: SHA-256 demonstrates hashing, but real password storage should use Argon2id, bcrypt, or scrypt with appropriate salts and work factors.""",
            ),
            (
                "What to tell your teacher",
                '"I implemented secure coding techniques in Python, including input validation, password hashing and output encoding. These techniques help prevent common security vulnerabilities."',
            ),
            (
                "Viva questions",
                """- What is secure coding?
- What is input validation?
- What is password hashing?
- What is output encoding?
- Why should passwords not be stored in plain text?""",
            ),
        ],
    },
    {
        "num": 12,
        "name": "Digital Signature using GPG",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To create and verify digital signatures using GPG."),
            (
                "Guide (theory, steps, commands)",
                """What is GPG?
GPG stands for GNU Privacy Guard. It is used for encryption, decryption and digital signatures.

A digital signature helps verify:
- Authenticity: Who signed the file?
- Integrity: Has the file been modified?
- Non-repudiation: Provides evidence that the holder of the signing key signed it.

Installation:
    sudo apt install gnupg -y

Perform the practical:
Step 1: Generate a key pair.
    gpg --full-generate-key
Select the key type and size, and enter your name and email.

Step 2: List your keys.
    gpg --list-keys

Step 3: Create a sample file.
    echo "This is my digital signature practical" > document.txt

Step 4: Sign the document.
    gpg --clearsign document.txt
This creates:
    document.txt.asc

Step 5: Verify the signature.
    gpg --verify document.txt.asc

Step 6: Modify the original signed content in a separate copy and verify again to understand signature failure.

How does it work?
1. GPG calculates a hash of the document.
2. The hash is signed using the private key.
3. The receiver verifies the signature using the public key.
4. If the content is modified, verification fails.""",
            ),
            (
                "What to tell your teacher",
                '"I generated a GPG key pair and digitally signed a document using my private key. Then I verified the signature using the public key to demonstrate document authenticity and integrity."',
            ),
            (
                "Viva questions",
                """- What is GPG?
- What is a digital signature?
- What is a public key?
- What is a private key?
- What is the difference between encryption and digital signing?""",
            ),
        ],
    },
    {
        "num": 13,
        "name": "Network Traffic Analysis using Wireshark",
        "tag": "",
        "sections": [
            ("Aim", "Aim: To analyze network traffic and identify security-related information using Wireshark."),
            (
                "Guide (theory, steps, commands)",
                """What is Wireshark?
Wireshark is a network protocol analyzer that captures and examines packets travelling through a network interface.

Installation:
    sudo apt install wireshark -y

Perform the practical:
Step 1: Start Wireshark.
    wireshark

Step 2: Select your network interface (e.g. eth0, ens33, wlan0).
Step 3: Start capturing packets.

Step 4: Open another terminal and generate traffic.
    ping -c 4 google.com

Step 5: Return to Wireshark. You should see packets appearing in the capture window.

Step 6: Apply display filters.
  Filter               | Purpose
  ---------------------+----------------------------------
  icmp                 | Shows ICMP packets
  dns                  | Shows DNS packets
  tcp                  | Shows TCP packets
  udp                  | Shows UDP packets
  http                 | Shows HTTP packets
  ip.addr == 127.0.0.1 | Shows packets involving localhost

Step 7: Select a packet and examine:
- Source IP address.
- Destination IP address.
- Protocol.
- Packet length.
- Packet details.

Step 8: Stop capturing and save your capture as a .pcapng file if required.""",
            ),
            (
                "What to tell your teacher",
                '"I used Wireshark to capture and analyze network packets. I generated ICMP traffic using ping and applied protocol filters to examine source addresses, destination addresses and packet information."',
            ),
            (
                "Viva questions",
                """- What is Wireshark?
- What is packet capturing?
- What is a protocol?
- What is an IP address?
- What is a packet filter?
- What is the difference between TCP and UDP?""",
            ),
        ],
    },
]


WINDOWS_GUIDES = {
    0: """## 1. Our practical preparation roadmap
You have 12 practicals, and we'll prepare them in this order.
  No. | Practical                        | Main tool
  ----+----------------------------------+----------------
  2   | Port and service scanning        | Nmap
  3   | Vulnerability scanning           | OpenVAS / GVM (Docker / Kali VM)
  4   | Password cracking                | John the Ripper
  5   | Firewall configuration           | Windows Firewall (netsh / PowerShell)
  6   | Intrusion detection              | Snort
  7   | Encryption and decryption        | OpenSSL
  8   | Web application security testing | OWASP ZAP
  9   | SQL Injection                    | DVWA / SQL
  10  | Cross-Site Scripting             | DVWA / Browser
  11  | Secure coding practices          | Python
  12  | Digital signatures               | GPG (Gpg4win)
  13  | Network traffic analysis         | Wireshark

## 2. Prepare Windows (PowerShell / CMD)
Step 1: Open PowerShell (Run as Administrator for firewall/packet tasks).

Step 2: Install common tools using winget:
    winget install Insecure.Nmap
    winget install ShiningLight.OpenSSL.Light
    winget install GnuPG.Gpg4win
    winget install WiresharkFoundation.Wireshark
    winget install Python.Python.3.12
    winget install Git.Git
    winget install OWASP.ZAP

Step 3: Verify installations (open a new PowerShell after installing):
    nmap --version
    openssl version
    gpg --version
    python --version
    git --version

Tip: Git for Windows also includes Git Bash and openssl.exe.""",
    2: """What is Nmap?
Nmap stands for Network Mapper. It discovers hosts, open ports, and services running on a network.

Installation on Windows:
    winget install Insecure.Nmap

Perform the practical (PowerShell / CMD):
Step 1: Check your machine's IP address:
    ipconfig

Step 2: Scan your own machine:
    nmap 127.0.0.1

Step 3: Perform a service version scan:
    nmap -sV 127.0.0.1

Step 4: Scan specific ports:
    nmap -p 22,80,443 127.0.0.1

Built-in PowerShell port check (no Nmap needed):
    Test-NetConnection 127.0.0.1 -Port 80

Understand the output:
  Output  | Meaning
  --------+-----------------------------
  PORT    | Port number
  STATE   | Open, closed, filtered
  SERVICE | Service associated with port
  VERSION | Detected service version""",
    3: """What is OpenVAS?
OpenVAS (part of Greenbone Vulnerability Management / GVM) is a Linux-based vulnerability scanner.

Running from Windows:
Option A (Docker Desktop on Windows):
    docker run -d -p 9392:9392 --name gvm immauss/openvas

Option B (Kali Linux VM in VMware/VirtualBox):
    sudo apt update && sudo apt install gvm -y
    sudo gvm-setup
    sudo gvm-start

Then open in your Windows browser:
    https://127.0.0.1:9392

Perform the practical:
1. Log in to the Greenbone dashboard.
2. Go to Scans -> Targets and create a target (your lab machine).
3. Create and start a scan task.
4. Open the report and inspect Critical / High / Medium / Low / Log findings.""",
    4: """What is John the Ripper?
John the Ripper is a password auditing tool that tests password hashes against wordlists.

Installation on Windows:
Download John the Ripper Jumbo for Windows from openwall.com/john (or run in WSL/Kali).

Perform the practical (PowerShell):
Step 1: Create a sample password file:
    "hello123" | Out-File -Encoding ascii password.txt

Step 2: Generate a SHA-256 hash using Python:
    python -c "import hashlib; print(hashlib.sha256(b'hello123').hexdigest())" | Out-File -Encoding ascii hash.txt

Step 3: Create a small wordlist:
    @("password","hello123","admin123","welcome") | Out-File -Encoding ascii wordlist.txt

Step 4: Run John:
    john --format=raw-sha256 --wordlist=wordlist.txt hash.txt

Step 5: Display recovered password:
    john --show --format=raw-sha256 hash.txt""",
    5: """What is a firewall?
A firewall monitors and controls incoming and outgoing network traffic using rules.

Perform the practical on Windows (Run PowerShell / CMD as Administrator):
Step 1: Check firewall status (CMD or PowerShell):
    netsh advfirewall show allprofiles
  Or in PowerShell:
    Get-NetFirewallProfile | Select-Object Name, Enabled

Step 2: Ensure the firewall is enabled:
    netsh advfirewall set allprofiles state on

Step 3: Allow incoming SSH (port 22):
    New-NetFirewallRule -DisplayName "Allow SSH" -Direction Inbound -LocalPort 22 -Protocol TCP -Action Allow

Step 4: Block incoming traffic on port 8080:
    New-NetFirewallRule -DisplayName "Block 8080" -Direction Inbound -LocalPort 8080 -Protocol TCP -Action Block

Step 5: Verify the rule exists:
    Get-NetFirewallRule -DisplayName "Block 8080" | Select-Object DisplayName, Enabled, Action

Step 6: Remove the test rule when finished:
    Remove-NetFirewallRule -DisplayName "Block 8080" """,
    6: """What is Snort?
Snort is an open-source Network Intrusion Detection and Prevention System (IDS/IPS).

Installation on Windows:
Download the Windows installer from snort.org (installs to C:\\Snort) and install Npcap.

Perform the practical (Run CMD / PowerShell as Administrator):
Step 1: Check network interfaces:
    ipconfig
    C:\\Snort\\bin\\snort.exe -W

Step 2: Check Snort version:
    C:\\Snort\\bin\\snort.exe -V

Step 3: Add a detection rule in C:\\Snort\\rules\\local.rules:
    alert icmp any any -> any any (msg:"ICMP Traffic Detected"; sid:1000001; rev:1;)

Step 4: Test the configuration:
    C:\\Snort\\bin\\snort.exe -T -c C:\\Snort\\etc\\snort.conf

Step 5: Run packet/alert mode on interface 1:
    C:\\Snort\\bin\\snort.exe -A console -i 1 -c C:\\Snort\\etc\\snort.conf""",
    7: """What is OpenSSL?
OpenSSL is a cryptographic toolkit for encryption, decryption, hashing, and certificates.

Installation on Windows:
    winget install ShiningLight.OpenSSL.Light
(Or use OpenSSL included with Git for Windows: "C:\\Program Files\\Git\\usr\\bin\\openssl.exe")

Part A: Symmetric encryption (AES-256-CBC) in PowerShell:
Step 1: Create a text file:
    "This is my secret message" | Out-File -Encoding ascii message.txt

Step 2: Encrypt the file (enter a password when prompted):
    openssl enc -aes-256-cbc -salt -pbkdf2 -in message.txt -out message.enc

Step 3: Decrypt the file:
    openssl enc -d -aes-256-cbc -pbkdf2 -in message.enc -out decrypted.txt

Step 4: Check the decrypted content:
    Get-Content decrypted.txt

Part B: Asymmetric encryption (RSA-2048) in PowerShell:
Step 1: Generate private key:
    openssl genpkey -algorithm RSA -out private.pem -pkeyopt rsa_keygen_bits:2048

Step 2: Extract public key:
    openssl pkey -in private.pem -pubout -out public.pem

Step 3: Create a short message:
    "Hello Cybersecurity" | Out-File -Encoding ascii secret.txt

Step 4: Encrypt with public key:
    openssl pkeyutl -encrypt -pubin -inkey public.pem -in secret.txt -out secret.enc

Step 5: Decrypt with private key:
    openssl pkeyutl -decrypt -inkey private.pem -in secret.enc -out recovered.txt

Step 6: Verify:
    Get-Content recovered.txt""",
    8: """What is OWASP ZAP?
OWASP ZAP (Zed Attack Proxy) is a web application security testing proxy.

Installation on Windows:
    winget install OWASP.ZAP

Perform the practical:
1. Open OWASP ZAP from the Start Menu.
2. Select a temporary session.
3. Open your browser via ZAP's Automated/Manual Explore option.
4. Visit a local test app URL, e.g.: http://127.0.0.1:8080
5. Inspect the Alerts tab for missing security headers, cookie flags, XSS, or SQLi indicators.
6. Export/generate a report.""",
    9: """What is SQL Injection?
SQL Injection occurs when untrusted user input manipulates a database SQL query.

Part A: Set up DVWA on Windows
Option 1 (Docker Desktop):
    docker run --rm -it -p 80:80 vulnerables/web-dvwa
  Then open: http://127.0.0.1/

Option 2 (XAMPP):
  Install XAMPP (Apache + MariaDB + PHP), place DVWA in C:\\xampp\\htdocs\\DVWA, start Apache & MySQL, and open http://127.0.0.1/DVWA/

Part B: Perform the demonstration
1. Log in to DVWA (admin / password) and create/reset the database.
2. Set DVWA Security to Low.
3. Open SQL Injection and test user input behavior.

Part C: Prevention (Python parameterized query):
    cursor.execute(
        "SELECT * FROM users WHERE username = %s",
        (username,)
    )""",
    10: """What is XSS?
Cross-Site Scripting (XSS) executes untrusted JavaScript in a user's browser.

Part A: Perform the practical on Windows
1. Open DVWA in your browser (from Practical 9).
2. Set DVWA Security to Low.
3. Open XSS (Reflected) and test:
    <script>alert('XSS Demonstration')</script>

Part B: Prevention demo in PowerShell (Python):
    python -c "import html; u = \\"<script>alert('XSS')</script>\\"; print(html.escape(u))"

Output:
    &lt;script&gt;alert(&#x27;XSS&#x27;)&lt;/script&gt;""",
    11: """What is secure coding?
Writing programs that validate input, encode output, and hash passwords safely.

Perform the practical in PowerShell:
Step 1: Create secure_app.py:
    @'
    import hashlib, re, html

    username = input("Enter username: ")
    if not re.fullmatch(r"[a-zA-Z0-9_]{3,20}", username):
        print("Invalid username")
    else:
        print("Valid username")

    password = "MyPassword123"
    hashed_password = hashlib.sha256(password.encode()).hexdigest()
    print("Password Hash:", hashed_password)

    user_input = "<script>alert('XSS')</script>"
    print("Safe Output:", html.escape(user_input))
    '@ | Out-File -Encoding utf8 secure_app.py

Step 2: Run the script:
    python secure_app.py

Step 3: Test with:
    rahul123   (Valid)
    rahul@123  (Invalid)""",
    12: """What is GPG?
GPG (GNU Privacy Guard) provides encryption and digital signatures.

Installation on Windows:
    winget install GnuPG.Gpg4win

Perform the practical (PowerShell / CMD):
Step 1: Generate a key pair:
    gpg --full-generate-key

Step 2: List your keys:
    gpg --list-keys

Step 3: Create a sample file:
    "This is my digital signature practical" | Out-File -Encoding ascii document.txt

Step 4: Sign the document (creates document.txt.asc):
    gpg --clearsign document.txt

Step 5: Verify the signature:
    gpg --verify document.txt.asc

Step 6: Modify a copy of document.txt.asc and run gpg --verify again to observe signature failure.""",
    13: """What is Wireshark?
Wireshark captures and analyzes network packets.

Installation on Windows:
    winget install WiresharkFoundation.Wireshark

Perform the practical:
Step 1: Open Wireshark from the Start Menu.
Step 2: Select your active interface (Wi-Fi, Ethernet, or Adapter for loopback traffic capture).
Step 3: Start capturing packets.
Step 4: Open PowerShell or CMD and generate ICMP traffic (note -n on Windows):
    ping -n 4 google.com

Step 5: Apply display filters in Wireshark:
  Filter               | Purpose
  ---------------------+----------------------------------
  icmp                 | Shows ICMP packets
  dns                  | Shows DNS packets
  tcp                  | Shows TCP packets
  udp                  | Shows UDP packets
  http                 | Shows HTTP packets
  ip.addr == 127.0.0.1 | Shows localhost packets

Step 6: Inspect Source IP, Destination IP, Protocol, and Length, then save as .pcapng.""",
}


def bash_escape_single_quoted(s: str) -> str:
    return s.replace("'", "'\"'\"'")


def build_sh() -> str:
    lines = [
        "echo `# <#` >/dev/null",
        "# CS Lab - menu viewer. Usage: curl -sL <url> | bash   (or: ... | bash -s 7)",
        "",
    ]
    nums = [str(p["num"]) for p in PRACTICALS]

    # Bash data
    for p in PRACTICALS:
        n = p["num"]
        lines.append(f"name_{n}='{bash_escape_single_quoted(p['name'])}'")
        lines.append(f"tag_{n}='{bash_escape_single_quoted(p['tag'])}'")
        lines.append(f"nsec_{n}={len(p['sections'])}")
        for idx, (sec_title, sec_body) in enumerate(p["sections"]):
            lines.append(f"sh_{n}_{idx}='{bash_escape_single_quoted(sec_title)}'")
            lines.append(f"s_{n}_{idx}() {{ cat <<'__CS_EOF__'")
            lines.append(sec_body)
            lines.append("__CS_EOF__")
            lines.append("}")
        lines.append("")

    lines.extend(
        [
            f'NUMS="{" ".join(nums)}"',
            "",
            'valid() { [[ "$1" =~ ^[0-9]+$ ]] && declare -p "name_$1" >/dev/null 2>&1; }',
            "show() {",
            '  local n=$1 nm="name_$1" tg="tag_$1" ns="nsec_$1" i sh',
            "  echo",
            '  if [ "$n" = "0" ]; then echo "===== ${!nm} ====="; else echo "===== Practical $n: ${!nm} ====="; fi',
            '  [ -n "${!tg}" ] && echo "(${!tg})"',
            "  for ((i=0;i<${!ns};i++)); do",
            '    sh="sh_${n}_${i}"',
            "    echo",
            '    echo "--- ${!sh} ---"',
            '    "s_${n}_${i}"',
            "  done",
            "  echo",
            "}",
            "",
            "if [ $# -gt 0 ]; then",
            '  if valid "$1"; then show "$1"; exit 0; fi',
            '  echo "Available: $NUMS"; exit 1',
            "fi",
            "",
            "if [ -r /dev/tty ]; then TTY=/dev/tty; else TTY=/dev/stdin; fi",
            "while true; do",
            "  echo",
            '  echo "========== CS Lab: Security Practicals =========="',
            "  echo",
            "  for i in $NUMS; do",
            '    nm="name_$i"',
            '    printf "%4d. %s\\n" "$i" "${!nm}"',
            "  done",
            "  echo",
            '  echo "   q. Quit"',
            '  printf "Select practical number: "',
            '  read -r c < "$TTY" || exit 0',
            '  case "$c" in',
            "    q|Q) exit 0 ;;",
            '    *) if valid "$c"; then',
            '         show "$c"; printf "Press Enter for menu..."; read -r _ < "$TTY" || exit 0',
            '       else echo "Invalid choice"; fi ;;',
            "  esac",
            "done",
            "exit",
            "#>",
            "# CS Lab - menu viewer. Usage: irm <url> | iex",
            "$names = @{}",
            "$tags = @{}",
            "$secs = @{}",
        ]
    )

    # PowerShell data
    for p in PRACTICALS:
        n = p["num"]
        ps_name = p["name"].replace("'", "''")
        ps_tag = p["tag"].replace("'", "''")
        lines.append(f"$names[{n}] = '{ps_name}'")
        lines.append(f"$tags[{n}] = '{ps_tag}'")
        lines.append(f"$secs[{n}] = @()")
        for sec_title, sec_body in p["sections"]:
            ps_sec = sec_title.replace("'", "''")
            ps_body = WINDOWS_GUIDES.get(n, sec_body) if sec_title in ("Setup guide", "Guide (theory, steps, commands)") else sec_body
            lines.append(f"$secs[{n}] += ,@('{ps_sec}', @'")
            lines.append(ps_body)
            lines.append("'@)")

    lines.extend(
        [
            f"$nums = @({','.join(nums)})",
            "",
            "while ($true) {",
            '  Write-Host ""',
            '  Write-Host "========== CS Lab: Security Practicals (Windows) =========="',
            '  Write-Host ""',
            '  foreach ($i in $nums) { Write-Host ("{0,4}. {1}" -f $i, $names[$i]) }',
            '  Write-Host ""',
            '  Write-Host "   q. Quit"',
            '  $c = Read-Host "Select practical number"',
            "  if ($c -match '^[qQ]$') { break }",
            "  $n = 0",
            "  if ([int]::TryParse($c, [ref]$n) -and $names.ContainsKey($n)) {",
            '    Write-Host ""',
            '    if ($n -eq 0) { Write-Host ("===== {0} =====" -f $names[$n]) } else { Write-Host ("===== Practical {0}: {1} =====" -f $n, $names[$n]) }',
            '    if ($tags[$n]) { Write-Host ("({0})" -f $tags[$n]) }',
            "    foreach ($s in $secs[$n]) {",
            '      Write-Host ""',
            '      Write-Host ("--- {0} ---" -f $s[0])',
            "      Write-Host $s[1]",
            "    }",
            '    Write-Host ""',
            '    [void](Read-Host "Press Enter for menu")',
            '  } else { Write-Host "Invalid choice" }',
            "}",
            "",
        ]
    )

    return "\n".join(lines)


def build_readme() -> str:
    lines = [
        "# CS Lab: Security Practicals",
        "",
        "Interactive terminal guide & reference docs for all 12 Cybersecurity practicals (plus Kali Linux setup).",
        "",
        "## Quick Run (after pushing to GitHub & creating your TinyURL)",
        "",
        "- **Mac/Linux:**",
        "  ```bash",
        "  curl -sL tinyurl.com/<your-alias> | bash",
        "  ```",
        "- **PowerShell:**",
        "  ```powershell",
        "  irm tinyurl.com/<your-alias> | iex",
        "  ```",
        "- **CMD:**",
        "  ```cmd",
        '  powershell -c "irm tinyurl.com/<your-alias> | iex"',
        "  ```",
        "",
        "---",
        "",
    ]

    for p in PRACTICALS:
        n = p["num"]
        title = p["name"] if n == 0 else f"Practical {n}: {p['name']}"
        lines.append(f"## {title}")
        if p["tag"]:
            lines.append(f"*{p['tag']}*")
        lines.append("")
        for sec_title, sec_body in p["sections"]:
            lines.append(f"### {sec_title}")
            lines.append("")
            lines.append(sec_body)
            lines.append("")
        lines.append("---")
        lines.append("")

    return "\n".join(lines)


def build_run_sh() -> str:
    run_cmds = {
        0: r"""echo "=== Kali Linux Setup & Tool Verification ==="
read -r -p "Run 'sudo apt update' and install common tools? [y/N]: " ans
if [[ "$ans" =~ ^[yY]$ ]]; then
  sudo apt update
  sudo apt install -y nmap john ufw snort openssl gpg wireshark python3 python3-pip git curl wget
fi
echo ""
echo "=== Checking Installed Versions ==="
for cmd in "nmap --version" "john --version" "snort -V" "openssl version" "gpg --version" "wireshark --version" "python3 --version"; do
  echo ">>> $cmd"
  eval "$cmd" 2>/dev/null | head -n 2 || echo "Not installed yet"
  echo ""
done""",
        2: r"""echo "=== Practical 2: Nmap ==="
echo ">>> ip addr"
ip addr | grep -E "inet |^[0-9]+:"
echo ""
echo ">>> nmap 127.0.0.1"
nmap 127.0.0.1
echo ""
echo ">>> nmap -sV 127.0.0.1"
nmap -sV 127.0.0.1
echo ""
echo ">>> nmap -p 22,80,443 127.0.0.1"
nmap -p 22,80,443 127.0.0.1""",
        3: r"""echo "=== Practical 3: OpenVAS / GVM ==="
if ! command -v gvm-start >/dev/null 2>&1; then
  read -r -p "GVM not found. Install 'gvm' via apt? [y/N]: " ans
  if [[ "$ans" =~ ^[yY]$ ]]; then
    sudo apt update && sudo apt install -y gvm
    sudo gvm-setup
  fi
fi
sudo gvm-check-setup || true
read -r -p "Start GVM services now? [y/N]: " start_ans
if [[ "$start_ans" =~ ^[yY]$ ]]; then
  sudo gvm-start
  echo "Open in browser: https://127.0.0.1:9392"
fi""",
        4: r"""echo "=== Practical 4: John the Ripper ==="
mkdir -p ~/cs-lab/p4 && cd ~/cs-lab/p4
echo -n "hello123" > password.txt
openssl passwd -1 -salt demo hello123 > hash.txt
echo "Generated hash: $(cat hash.txt)"
echo -e "password\nhello123\nadmin123\nwelcome" > wordlist.txt
echo ""
echo ">>> Running John the Ripper..."
john --format=md5crypt --wordlist=wordlist.txt hash.txt
echo ""
echo ">>> Recovered password:"
john --show --format=md5crypt hash.txt""",
        5: r"""echo "=== Practical 5: UFW Firewall ==="
sudo ufw status
echo ">>> Enabling UFW and allowing SSH (22/tcp)..."
sudo ufw allow 22/tcp
sudo ufw --force enable
echo ">>> Denying port 8080/tcp..."
sudo ufw deny 8080/tcp
sudo ufw status numbered
read -r -p "Press Enter to delete the test deny 8080/tcp rule..." _
sudo ufw delete deny 8080/tcp
sudo ufw status numbered""",
        6: r"""echo "=== Practical 6: Snort ==="
ip a | grep -E "inet |^[0-9]+:"
echo ""
snort -V || echo "Snort not installed. Install with: sudo apt install snort -y"
if [ -f /etc/snort/snort.conf ]; then
  echo ">>> Testing Snort config..."
  sudo snort -T -c /etc/snort/snort.conf
else
  echo "Note: /etc/snort/snort.conf not found (Snort 3 uses /etc/snort/snort.lua)."
fi""",
        7: r"""echo "=== Practical 7: OpenSSL Encryption & Decryption ==="
mkdir -p ~/cs-lab/p7 && cd ~/cs-lab/p7
echo "--- Part A: Symmetric (AES-256-CBC) ---"
echo "This is my secret message" > message.txt
openssl enc -aes-256-cbc -salt -pbkdf2 -pass pass:lab123 -in message.txt -out message.enc
openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:lab123 -in message.enc -out decrypted.txt
echo "Decrypted: $(cat decrypted.txt)"
echo ""
echo "--- Part B: Asymmetric (RSA-2048) ---"
openssl genpkey -algorithm RSA -out private.pem -pkeyopt rsa_keygen_bits:2048
openssl pkey -in private.pem -pubout -out public.pem
echo "Hello Cybersecurity" > secret.txt
openssl pkeyutl -encrypt -pubin -inkey public.pem -in secret.txt -out secret.enc
openssl pkeyutl -decrypt -inkey private.pem -in secret.enc -out recovered.txt
echo "Recovered: $(cat recovered.txt)" """,
        8: r"""echo "=== Practical 8: OWASP ZAP ==="
if ! command -v zaproxy >/dev/null 2>&1; then
  read -r -p "zaproxy not found. Install via apt? [y/N]: " ans
  if [[ "$ans" =~ ^[yY]$ ]]; then
    sudo apt update && sudo apt install -y zaproxy
  fi
fi
echo "Launching OWASP ZAP..."
zaproxy >/dev/null 2>&1 &
echo "ZAP started in background." """,
        9: r"""echo "=== Practical 9: SQL Injection (DVWA) ==="
if [ -d /var/www/html/DVWA ]; then
  sudo service apache2 start
  sudo service mariadb start
  echo "DVWA is ready at: http://127.0.0.1/DVWA/"
else
  echo "DVWA not found at /var/www/html/DVWA."
  read -r -p "Install apache2, mariadb, php and clone DVWA? [y/N]: " ans
  if [[ "$ans" =~ ^[yY]$ ]]; then
    sudo apt update && sudo apt install -y apache2 mariadb-server php php-mysqli php-gd git
    sudo service apache2 start
    sudo service mariadb start
    sudo git clone https://github.com/digininja/DVWA.git /var/www/html/DVWA
    sudo cp /var/www/html/DVWA/config/config.inc.php.dist /var/www/html/DVWA/config/config.inc.php
    echo "Cloned DVWA. Configure DB credentials in /var/www/html/DVWA/config/config.inc.php and open http://127.0.0.1/DVWA/"
  fi
fi""",
        10: r"""echo "=== Practical 10: Cross-Site Scripting (XSS) ==="
echo ">>> Python output encoding prevention demo:"
python3 -c "import html; u = \"<script>alert('XSS')</script>\"; print('Raw: ', u); print('Safe:', html.escape(u))"
echo ""
if [ -d /var/www/html/DVWA ]; then
  sudo service apache2 start 2>/dev/null || true
  echo "Open DVWA XSS (Reflected): http://127.0.0.1/DVWA/vulnerabilities/xss_r/"
fi""",
        11: r"""echo "=== Practical 11: Secure Coding Practices ==="
mkdir -p ~/cs-lab/p11 && cd ~/cs-lab/p11
cat <<'__PY__' > secure_app.py
import hashlib
import re
import html

username = input("Enter username: ")
if not re.fullmatch(r"[a-zA-Z0-9_]{3,20}", username):
    print("Invalid username")
else:
    print("Valid username")

password = "MyPassword123"
hashed_password = hashlib.sha256(password.encode()).hexdigest()
print("Password Hash:", hashed_password)

user_input = "<script>alert('XSS')</script>"
safe_input = html.escape(user_input)
print("Safe Output:", safe_input)
__PY__
python3 secure_app.py""",
        12: r"""echo "=== Practical 12: Digital Signature using GPG ==="
mkdir -p ~/cs-lab/p12 && cd ~/cs-lab/p12
if ! gpg --list-secret-keys --with-colons | grep -q "^sec"; then
  echo "No GPG secret key found. Launching key generation..."
  gpg --full-generate-key
fi
gpg --list-keys
echo "This is my digital signature practical" > document.txt
gpg --clearsign --yes document.txt
echo ">>> Verifying signature:"
gpg --verify document.txt.asc""",
        13: r"""echo "=== Practical 13: Network Traffic Analysis (Wireshark) ==="
if command -v wireshark >/dev/null 2>&1; then
  echo "Launching Wireshark in background..."
  wireshark >/dev/null 2>&1 &
else
  echo "Wireshark not found. Install with: sudo apt install wireshark -y"
fi
echo ">>> Generating sample ICMP traffic (ping -c 4 google.com)..."
ping -c 4 google.com""",
    }

    lines = [
        "echo `# <#` >/dev/null",
        "# CS Lab - interactive View/Run menu. Usage: curl -sL <url> | bash",
        "",
    ]
    nums = [str(p["num"]) for p in PRACTICALS]

    for p in PRACTICALS:
        n = p["num"]
        lines.append(f"name_{n}='{bash_escape_single_quoted(p['name'])}'")
        lines.append(f"tag_{n}='{bash_escape_single_quoted(p['tag'])}'")
        lines.append(f"nsec_{n}={len(p['sections'])}")
        for idx, (sec_title, sec_body) in enumerate(p["sections"]):
            lines.append(f"sh_{n}_{idx}='{bash_escape_single_quoted(sec_title)}'")
            lines.append(f"s_{n}_{idx}() {{ cat <<'__CS_EOF__'")
            lines.append(sec_body)
            lines.append("__CS_EOF__")
            lines.append("}")
        lines.append(f"run_src_{n}() {{ cat <<'__CS_RUN_EOF__'")
        lines.append(run_cmds[n])
        lines.append("__CS_RUN_EOF__")
        lines.append("}")
        lines.append("")

    lines.extend(
        [
            f'NUMS="{" ".join(nums)}"',
            "",
            'valid() { [[ "$1" =~ ^[0-9]+$ ]] && declare -p "name_$1" >/dev/null 2>&1; }',
            "show() {",
            '  local n=$1 nm="name_$1" tg="tag_$1" ns="nsec_$1" i sh',
            "  echo",
            '  if [ "$n" = "0" ]; then echo "===== ${!nm} ====="; else echo "===== Practical $n: ${!nm} ====="; fi',
            '  [ -n "${!tg}" ] && echo "(${!tg})"',
            "  for ((i=0;i<${!ns};i++)); do",
            '    sh="sh_${n}_${i}"',
            "    echo",
            '    echo "--- ${!sh} ---"',
            '    "s_${n}_${i}"',
            "  done",
            "  echo",
            "}",
            "",
            "launch_run() {",
            '  local n=$1 mode=$2 tmp="/tmp/cs_lab_p${1}.sh"',
            '  "run_src_${n}" > "$tmp"',
            '  chmod +x "$tmp"',
            '  if [ "$mode" = "here" ]; then',
            '    bash "$tmp"',
            "    return",
            "  fi",
            '  if [ "$(uname -s)" = "Darwin" ]; then',
            '    osascript -e "tell application \\"Terminal\\" to do script \\"bash $tmp\\"" >/dev/null 2>&1 && echo "Opened in new Terminal window." && return',
            "  fi",
            '  if [ -n "${DISPLAY:-}${WAYLAND_DISPLAY:-}" ]; then',
            '    for term in xfce4-terminal gnome-terminal konsole mate-terminal x-terminal-emulator xterm; do',
            '      if command -v "$term" >/dev/null 2>&1; then',
            '        case "$term" in',
            '          xfce4-terminal) "$term" --title="CS Lab - Practical $n" -e "bash -c \'bash $tmp; exec bash\'" >/dev/null 2>&1 & ;;',
            '          gnome-terminal) "$term" -- bash -c "bash $tmp; exec bash" >/dev/null 2>&1 & ;;',
            '          *) "$term" -e "bash -c \'bash $tmp; exec bash\'" >/dev/null 2>&1 & ;;',
            "        esac",
            '        echo "Launched Practical $n in a new $term window."',
            "        return",
            "      fi",
            "    done",
            "  fi",
            '  echo "No GUI terminal detected; running in current terminal..."',
            '  bash "$tmp"',
            "}",
            "",
            "if [ $# -gt 0 ]; then",
            '  if valid "$1"; then',
            '    if [ "${2:-}" = "run" ]; then launch_run "$1" here; else show "$1"; fi',
            "    exit 0",
            "  fi",
            '  echo "Available: $NUMS"; exit 1',
            "fi",
            "",
            "if [ -r /dev/tty ]; then TTY=/dev/tty; else TTY=/dev/stdin; fi",
            "while true; do",
            "  echo",
            '  echo "========== CS Lab: Security Practicals (View / Run) =========="',
            "  echo",
            "  for i in $NUMS; do",
            '    nm="name_$i"',
            '    printf "%4d. %s\\n" "$i" "${!nm}"',
            "  done",
            "  echo",
            '  echo "   q. Quit"',
            '  printf "Select practical number: "',
            '  read -r c < "$TTY" || exit 0',
            '  case "$c" in',
            "    q|Q) exit 0 ;;",
            '    *) if valid "$c"; then',
            '         echo "  [v] View guide   [r] Run in new terminal   [c] Run here   [b] Back"',
            '         printf "  Action [v/r/c/b]: "',
            '         read -r act < "$TTY" || exit 0',
            '         case "$act" in',
            '           r|R) launch_run "$c" new ;;',
            '           c|C) launch_run "$c" here; printf "Press Enter for menu..."; read -r _ < "$TTY" || exit 0 ;;',
            "           b|B) ;;",
            '           *) show "$c"; printf "Press Enter for menu..."; read -r _ < "$TTY" || exit 0 ;;',
            "         esac",
            '       else echo "Invalid choice"; fi ;;',
            "  esac",
            "done",
            "exit",
            "#>",
            "# CS Lab - View / Run menu (PowerShell). Usage: irm <url> | iex",
            "$names = @{}",
            "$tags = @{}",
            "$secs = @{}",
            "$runs = @{}",
        ]
    )

    ps_run_cmds = {
        0: r"""Write-Host "=== Windows Setup & Tool Check ==="
foreach ($cmd in @("nmap --version", "openssl version", "gpg --version", "python --version", "git --version")) {
  Write-Host ">>> $cmd"
  try { Invoke-Expression $cmd | Select-Object -First 2 } catch { Write-Host "Not installed / not in PATH" }
  Write-Host ""
}
$ans = Read-Host "Install missing tools via winget? (nmap, openssl, gpg4win, wireshark, python, zap) [y/N]"
if ($ans -match '^[yY]$') {
  foreach ($pkg in @("Insecure.Nmap", "ShiningLight.OpenSSL.Light", "GnuPG.Gpg4win", "WiresharkFoundation.Wireshark", "Python.Python.3.12", "OWASP.ZAP")) {
    winget install --id $pkg --accept-source-agreements --accept-package-agreements
  }
}""",
        2: r"""Write-Host "=== Practical 2: Nmap (Windows) ==="
ipconfig | Select-String "IPv4|Adapter"
Write-Host ""
Write-Host ">>> Test-NetConnection 127.0.0.1 -Port 80"
Test-NetConnection 127.0.0.1 -Port 80
if (Get-Command nmap -ErrorAction SilentlyContinue) {
  Write-Host ">>> nmap 127.0.0.1"
  nmap 127.0.0.1
  Write-Host ">>> nmap -sV 127.0.0.1"
  nmap -sV 127.0.0.1
  Write-Host ">>> nmap -p 22,80,443 127.0.0.1"
  nmap -p 22,80,443 127.0.0.1
} else {
  Write-Host "nmap not found. Install with: winget install Insecure.Nmap"
}""",
        3: r"""Write-Host "=== Practical 3: OpenVAS / GVM ==="
if (Get-Command docker -ErrorAction SilentlyContinue) {
  $ans = Read-Host "Start OpenVAS/GVM via Docker (port 9392)? [y/N]"
  if ($ans -match '^[yY]$') {
    docker run -d -p 9392:9392 --name gvm immauss/openvas
    Write-Host "Open in browser: https://127.0.0.1:9392"
  }
} else {
  Write-Host "OpenVAS/GVM requires Docker Desktop on Windows or a Kali Linux VM."
  Write-Host "Once running, open: https://127.0.0.1:9392"
}""",
        4: r"""Write-Host "=== Practical 4: John the Ripper (Windows) ==="
$dir = Join-Path $env:USERPROFILE "cs-lab\p4"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Set-Location $dir
"hello123" | Out-File -Encoding ascii password.txt
python -c "import hashlib; print(hashlib.sha256(b'hello123').hexdigest())" | Out-File -Encoding ascii hash.txt
@("password","hello123","admin123","welcome") | Out-File -Encoding ascii wordlist.txt
Write-Host "Created password.txt, hash.txt, wordlist.txt in $dir"
if (Get-Command john -ErrorAction SilentlyContinue) {
  john --format=raw-sha256 --wordlist=wordlist.txt hash.txt
  john --show --format=raw-sha256 hash.txt
} else {
  Write-Host "john.exe not in PATH. Download John the Ripper Jumbo for Windows or run in Kali/WSL."
}""",
        5: r"""Write-Host "=== Practical 5: Windows Firewall ==="
Get-NetFirewallProfile | Select-Object Name, Enabled
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
  Write-Host "Note: Run PowerShell as Administrator to add/remove firewall rules."
} else {
  Write-Host ">>> Creating test rule 'Block 8080'..."
  New-NetFirewallRule -DisplayName "Block 8080" -Direction Inbound -LocalPort 8080 -Protocol TCP -Action Block | Out-Null
  Get-NetFirewallRule -DisplayName "Block 8080" | Select-Object DisplayName, Enabled, Action
  [void](Read-Host "Press Enter to remove the test 'Block 8080' rule")
  Remove-NetFirewallRule -DisplayName "Block 8080"
  Write-Host "Removed test rule."
}""",
        6: r"""Write-Host "=== Practical 6: Snort (Windows) ==="
Get-NetAdapter | Select-Object Name, Status, MacAddress
if (Test-Path "C:\Snort\bin\snort.exe") {
  & "C:\Snort\bin\snort.exe" -V
  & "C:\Snort\bin\snort.exe" -W
} else {
  Write-Host "Snort not found at C:\Snort\bin\snort.exe. Install from snort.org + Npcap."
}""",
        7: r"""Write-Host "=== Practical 7: OpenSSL (Windows) ==="
$ossl = Get-Command openssl -ErrorAction SilentlyContinue
if (-not $ossl -and (Test-Path "C:\Program Files\Git\usr\bin\openssl.exe")) { $ossl = "C:\Program Files\Git\usr\bin\openssl.exe" }
if (-not $ossl) { Write-Host "openssl not found. Install via: winget install ShiningLight.OpenSSL.Light"; return }
$dir = Join-Path $env:USERPROFILE "cs-lab\p7"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Set-Location $dir
"This is my secret message" | Out-File -Encoding ascii message.txt
& $ossl enc -aes-256-cbc -salt -pbkdf2 -pass pass:lab123 -in message.txt -out message.enc
& $ossl enc -d -aes-256-cbc -pbkdf2 -pass pass:lab123 -in message.enc -out decrypted.txt
Write-Host "Symmetric Decrypted:" (Get-Content decrypted.txt)
& $ossl genpkey -algorithm RSA -out private.pem -pkeyopt rsa_keygen_bits:2048 2>$null
& $ossl pkey -in private.pem -pubout -out public.pem 2>$null
"Hello Cybersecurity" | Out-File -Encoding ascii secret.txt
& $ossl pkeyutl -encrypt -pubin -inkey public.pem -in secret.txt -out secret.enc
& $ossl pkeyutl -decrypt -inkey private.pem -in secret.enc -out recovered.txt
Write-Host "Asymmetric Recovered:" (Get-Content recovered.txt)""",
        8: r"""Write-Host "=== Practical 8: OWASP ZAP ==="
$zap = Get-Command zaproxy -ErrorAction SilentlyContinue
if ($zap) { Start-Process zaproxy }
elseif (Test-Path "C:\Program Files\ZAP\Zed Attack Proxy\ZAP.exe") { Start-Process "C:\Program Files\ZAP\Zed Attack Proxy\ZAP.exe" }
else { Write-Host "OWASP ZAP not found. Install with: winget install OWASP.ZAP" }""",
        9: r"""Write-Host "=== Practical 9: SQL Injection (DVWA) ==="
if (Get-Command docker -ErrorAction SilentlyContinue) {
  $ans = Read-Host "Run DVWA in Docker on http://127.0.0.1/? [y/N]"
  if ($ans -match '^[yY]$') {
    docker run --rm -d -p 80:80 --name dvwa vulnerables/web-dvwa
    Start-Process "http://127.0.0.1/"
  }
} else {
  Write-Host "Start XAMPP (Apache + MySQL) or Docker, then open http://127.0.0.1/DVWA/"
}""",
        10: r"""Write-Host "=== Practical 10: XSS Prevention Demo ==="
python -c "import html; u = '<script>alert(1)</script>'; print('Raw: ', u); print('Safe:', html.escape(u))"
Write-Host "For DVWA Reflected XSS, open: http://127.0.0.1/DVWA/vulnerabilities/xss_r/" """,
        11: r"""Write-Host "=== Practical 11: Secure Coding Practices ==="
$dir = Join-Path $env:USERPROFILE "cs-lab\p11"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Set-Location $dir
@(
  'import hashlib, re, html'
  ''
  'username = input("Enter username: ")'
  'if not re.fullmatch(r"[a-zA-Z0-9_]{3,20}", username):'
  '    print("Invalid username")'
  'else:'
  '    print("Valid username")'
  ''
  'password = "MyPassword123"'
  'hashed_password = hashlib.sha256(password.encode()).hexdigest()'
  'print("Password Hash:", hashed_password)'
  ''
  'user_input = "<script>alert(''XSS'')</script>"'
  'print("Safe Output:", html.escape(user_input))'
) | Out-File -Encoding utf8 secure_app.py
python secure_app.py""",
        12: r"""Write-Host "=== Practical 12: Digital Signature using GPG ==="
if (-not (Get-Command gpg -ErrorAction SilentlyContinue)) {
  Write-Host "gpg not found. Install with: winget install GnuPG.Gpg4win"
  return
}
$dir = Join-Path $env:USERPROFILE "cs-lab\p12"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Set-Location $dir
$hasKey = gpg --list-secret-keys --with-colons | Select-String "^sec"
if (-not $hasKey) { gpg --full-generate-key }
gpg --list-keys
"This is my digital signature practical" | Out-File -Encoding ascii document.txt
gpg --clearsign --yes document.txt
gpg --verify document.txt.asc""",
        13: r"""Write-Host "=== Practical 13: Network Traffic Analysis (Wireshark) ==="
if (Test-Path "C:\Program Files\Wireshark\Wireshark.exe") {
  Start-Process "C:\Program Files\Wireshark\Wireshark.exe"
} else {
  Write-Host "Wireshark not found. Install with: winget install WiresharkFoundation.Wireshark"
}
Write-Host ">>> Generating ICMP traffic: ping -n 4 google.com"
ping -n 4 google.com""",
    }

    for p in PRACTICALS:
        n = p["num"]
        ps_name = p["name"].replace("'", "''")
        ps_tag = p["tag"].replace("'", "''")
        lines.append(f"$names[{n}] = '{ps_name}'")
        lines.append(f"$tags[{n}] = '{ps_tag}'")
        lines.append(f"$secs[{n}] = @()")
        for sec_title, sec_body in p["sections"]:
            ps_sec = sec_title.replace("'", "''")
            ps_body = WINDOWS_GUIDES.get(n, sec_body) if sec_title in ("Setup guide", "Guide (theory, steps, commands)") else sec_body
            lines.append(f"$secs[{n}] += ,@('{ps_sec}', @'")
            lines.append(ps_body)
            lines.append("'@)")
        lines.append(f"$runs[{n}] = @'")
        lines.append(ps_run_cmds[n])
        lines.append("'@")

    lines.extend(
        [
            f"$nums = @({','.join(nums)})",
            "",
            "while ($true) {",
            '  Write-Host ""',
            '  Write-Host "========== CS Lab: Security Practicals (View / Run - Windows) =========="',
            '  Write-Host ""',
            '  foreach ($i in $nums) { Write-Host ("{0,4}. {1}" -f $i, $names[$i]) }',
            '  Write-Host ""',
            '  Write-Host "   q. Quit"',
            '  $c = Read-Host "Select practical number"',
            "  if ($c -match '^[qQ]$') { break }",
            "  $n = 0",
            "  if ([int]::TryParse($c, [ref]$n) -and $names.ContainsKey($n)) {",
            '    $act = Read-Host "  [v] View guide  [r] Run in new PowerShell  [c] Run here  [b] Back"',
            "    if ($act -match '^[bB]$') { continue }",
            "    if ($act -match '^[rRcC]$') {",
            '      $tmp = Join-Path $env:TEMP ("cs_lab_p{0}.ps1" -f $n)',
            '      $runs[$n] | Out-File -Encoding utf8 -FilePath $tmp',
            "      if ($act -match '^[rR]$') {",
            '        Start-Process powershell -ArgumentList @("-NoExit", "-ExecutionPolicy", "Bypass", "-File", $tmp)',
            '        Write-Host ("Launched Practical {0} in a new PowerShell window." -f $n)',
            "      } else {",
            "        & $tmp",
            '        Write-Host ""',
            '        [void](Read-Host "Press Enter for menu")',
            "      }",
            "      continue",
            "    }",
            '    Write-Host ""',
            '    if ($n -eq 0) { Write-Host ("===== {0} =====" -f $names[$n]) } else { Write-Host ("===== Practical {0}: {1} =====" -f $n, $names[$n]) }',
            '    if ($tags[$n]) { Write-Host ("({0})" -f $tags[$n]) }',
            "    foreach ($s in $secs[$n]) {",
            '      Write-Host ""',
            '      Write-Host ("--- {0} ---" -f $s[0])',
            "      Write-Host $s[1]",
            "    }",
            '    Write-Host ""',
            '    [void](Read-Host "Press Enter for menu")',
            '  } else { Write-Host "Invalid choice" }',
            "}",
            "",
        ]
    )

    return "\n".join(lines)


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    (out_dir / "cs-lab.sh").write_text(build_sh(), encoding="utf-8", newline="\n")
    (out_dir / "cs-lab-run.sh").write_text(build_run_sh(), encoding="utf-8", newline="\n")
    (out_dir / "README.md").write_text(build_readme(), encoding="utf-8", newline="\n")
    print("Generated cs-lab.sh, cs-lab-run.sh, and README.md")


if __name__ == "__main__":
    main()
