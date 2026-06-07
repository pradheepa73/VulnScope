from flask import Flask, render_template, request
import socket
import requests

app = Flask(__name__)

# ---------------- PORT SCANNER ---------------- #

def scan_ports(target):

    common_ports = [21, 22, 23, 25, 80, 443]
    open_ports = []

    for port in common_ports:

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            open_ports.append(port)

        s.close()

    return open_ports


# ---------------- SECURITY HEADER CHECKER ---------------- #

def check_headers(url):

    security_headers = [
        "X-Frame-Options",
        "Content-Security-Policy",
        "X-XSS-Protection"
    ]

    found_headers = {}

    try:

        response = requests.get("https://" + url)

        headers = response.headers

        for header in security_headers:

            if header in headers:
                found_headers[header] = "Present"
            else:
                found_headers[header] = "Missing"

    except:
        found_headers["Error"] = "Website not reachable"

    return found_headers


# ---------------- HOME ROUTE ---------------- #

@app.route('/', methods=['GET', 'POST'])

def home():

    result = None
    header_results = None

    if request.method == 'POST':

        target = request.form['target']

        ports = scan_ports(target)

        header_results = check_headers(target)

        result = {
            "target": target,
            "ports": ports
        }

    return render_template(
        'index.html',
        result=result,
        headers=header_results
    )


if __name__ == '__main__':
    app.run(debug=True)