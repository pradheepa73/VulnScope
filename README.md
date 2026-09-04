# 🔍 VulnScope

### *Web Vulnerability Scanner & Security Header Analyzer*

[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Render](https://img.shields.io/badge/Render-Deployed-46E3B7?logo=render&logoColor=white)](https://render.com)
[![License](https://img.shields.io/badge/License-Educational-brightgreen)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Completed-success)](https://github.com/pradheepa73/VulnScope)

### 🌐 [Live Demo](https://vulnscope-4.onrender.com) | 📂 [GitHub Repository](https://github.com/pradheepa73/VulnScope)

---

</div>

## 📖 **Overview**

**VulnScope** is a professional Flask-based web application that scans websites for **open ports** and analyzes **security headers** like CSP, X-Frame-Options, and X-XSS-Protection. It helps security professionals and developers identify misconfigurations and vulnerabilities in web applications.

> 🔍 **What makes VulnScope powerful?**  
> Combines port scanning with comprehensive security header analysis, storing scan history in SQLite and generating detailed reports.

---

## ✨ **Features**

| Feature | Description |
|---------|-------------|
| 🌐 **Port Scanning** | Scan for open ports on target domains |
| 🛡️ **Security Headers Analysis** | Checks CSP, X-Frame-Options, X-XSS-Protection, HSTS |
| 📊 **PDF Reports** | Generate professional security reports |
| 🗄️ **Scan History** | Store and track all previous scans in SQLite |
| 🎯 **Target Validation** | Validates URLs before scanning |
| 📱 **Responsive Design** | Works on all devices |
| 🔒 **Zero Data Storage** | No passwords or sensitive data stored |

---

## 🛠️ **Technologies Used**

| Category | Technology |
|----------|------------|
| **Backend** | Python, Flask |
| **Database** | SQLite |
| **Frontend** | HTML5, CSS3, JavaScript |
| **PDF Generation** | ReportLab |
| **Deployment** | Render |

---

## 📁 **Project Structure**

```
VulnScope/
│
├── app.py                    # Main Flask application
├── report_generator.py       # PDF report generation
├── requirements.txt          # Python dependencies
├── database.db               # SQLite database
├── scan_report.pdf           # Sample report
│
├── static/                   # Static assets
│   └── (CSS, JS files)
│
├── templates/                # HTML templates
│   └── index.html            # Main UI
│
├── .vscode/                  # VS Code settings
├── __pycache__/              # Python cache
│
└── README.md                 # Documentation
```

---

## 📦 **Installation**

### Prerequisites
- Python 3.8 or higher
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/pradheepa73/VulnScope.git
cd VulnScope
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

### Step 5: Open Browser
```
http://127.0.0.1:5000
```

---

## 🚀 **Deployment**

### Deploy to Render (Recommended)
1. Push your code to GitHub
2. Go to [Render.com](https://render.com)
3. Click **New Web Service**
4. Connect your GitHub repository
5. Use these settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
6. Click **Deploy**

### Live Demo
🌐 **https://vulnscope-4.onrender.com**

---

## 🎯 **How It Works**

1. **User enters** a target URL
2. **VulnScope validates** the URL
3. **Port Scanner** checks for open ports
4. **Security Headers** are analyzed
5. **Results** are displayed and stored in database
6. **PDF Report** can be generated and downloaded

---

## 📊 **What Gets Scanned**

| Scan Type | Details |
|-----------|---------|
| **Open Ports** | Common ports (80, 443, 22, 21, etc.) |
| **CSP** | Content-Security-Policy header |
| **X-Frame-Options** | Clickjacking protection |
| **X-XSS-Protection** | Cross-site scripting protection |
| **HSTS** | HTTP Strict Transport Security |

---

## 🔮 **Future Enhancements**

| Feature | Description |
|---------|-------------|
| 🔍 **Subdomain Enumeration** | Discover subdomains of target |
| ⚡ **Rate Limiting** | Prevent abuse |
| 📧 **Email Reports** | Send scan reports via email |
| 🎨 **Dark Theme** | UI theme toggle |
| 🌍 **Multi-language** | Internationalization support |

---

## 👤 **Author**

<div align="center">

**Pradheepa M**  
*Cybersecurity Enthusiast*

[![GitHub](https://img.shields.io/badge/GitHub-pradheepa73-181717?logo=github)](https://github.com/pradheepa73)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Pradheepa-0A66C2?logo=linkedin)](https://www.linkedin.com/in/pradheepa-m-051728372)

</div>

---

## 📝 **License**

This project is created for **educational and internship purposes**.

---

<div align="center">

### 🔍 *Scan. Detect. Secure.*

### Made with ❤️ by Pradheepa M

</div>
```

---

