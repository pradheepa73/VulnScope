from flask import Flask, render_template, request, send_file
import socket
import requests
import sqlite3
import os

from report_generator import generate_pdf

app = Flask(__name__)

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect('database.db', check_same_thread=False)

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS scans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    target TEXT,
    risk TEXT
)
''')

conn.commit()

# ---------------- PORT SCANNER ---------------- #

def scan_ports(target):

    ports = {
        21: "FTP",
        22: "SSH",
        23: "TELNET",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        443: "HTTPS",
        3306: "MYSQL"
    }

    open_ports = []

    for port, service in ports.items():

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:

            open_ports.append({
                "port": port,
                "service": service
            })

        s.close()

    return open_ports

# ---------------- HEADER CHECKER ---------------- #

def check_headers(target):

    security_headers = [
        "X-Frame-Options",
        "Content-Security-Policy",
        "X-XSS-Protection"
    ]

    found_headers = {}

    try:

        response = requests.get("https://" + target)

        headers = response.headers

        for header in security_headers:

            if header in headers:
                found_headers[header] = "Present"
            else:
                found_headers[header] = "Missing"

    except:

        found_headers["Error"] = "Website not reachable"

    return found_headers

# ---------------- PASSWORD CHECKER ---------------- #

def check_password_strength(password):

    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char in "!@#$%^&*" for char in password):
        score += 1

    if score <= 1:
        return "Weak"

    elif score <= 3:
        return "Medium"

    else:
        return "Strong"

# ---------------- RISK LEVEL ---------------- #

def calculate_risk(open_ports):

    if len(open_ports) >= 4:
        return "High"

    elif len(open_ports) >= 2:
        return "Medium"

    else:
        return "Low"

# ---------------- MAIN ROUTE ---------------- #

@app.route('/', methods=['GET', 'POST'])

def home():

    result = None
    headers = None
    risk = None
    password_strength = None

    if request.method == 'POST':

        target = request.form['target']

        password = request.form['password']

        open_ports = scan_ports(target)

        headers = check_headers(target)

        risk = calculate_risk(open_ports)

        password_strength = check_password_strength(password)

        cursor.execute(
            "INSERT INTO scans (target, risk) VALUES (?, ?)",
            (target, risk)
        )

        conn.commit()

        result = {
            "target": target,
            "ports": open_ports
        }

    return render_template(
        'index.html',
        result=result,
        headers=headers,
        risk=risk,
        password_strength=password_strength
    )

# ---------------- PDF REPORT ---------------- #

@app.route('/download_report')

def download_report():

    target = "Sample Target"

    ports = [80, 443]

    headers = {
        "X-Frame-Options": "Present",
        "Content-Security-Policy": "Missing"
    }

    risk = "Medium"

    generate_pdf(target, ports, headers, risk)

    return send_file(
        "scan_report.pdf",
        as_attachment=True
    )

# ---------------- HISTORY ---------------- #

@app.route('/history')

def history():

    cursor.execute("SELECT * FROM scans")

    scans = cursor.fetchall()

    return render_template(
        'history.html',
        scans=scans
    )

# ---------------- RUN APP ---------------- #

if __name__ == '__main__':

    port = int(os.environ.get("PORT", 5000))

    app.run(host='0.0.0.0', port=port)