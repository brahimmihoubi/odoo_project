# OdooAI Dashboard - Business Intelligence

[![Build Status](https://runbot.odoo.com/runbot/badge/flat/1/master.svg)](https://runbot.odoo.com/runbot)
[![Tech Doc](https://img.shields.io/badge/master-docs-875A7B.svg?style=flat&colorA=8F8F8F)](https://www.odoo.com/documentation/master)
[![Help](https://img.shields.io/badge/master-help-875A7B.svg?style=flat&colorA=8F8F8F)](https://www.odoo.com/forum/help-1)

---

## 🚀 Overview

The **OdooAI Dashboard** is a modern, responsive Business Intelligence application built on top of Odoo. It provides comprehensive insights and AI-driven analytics through a premium, dark-mode-first interface. The dashboard integrates with Google's Gemini AI to generate automated business reports and supports an interactive floating chatbot for real-time business queries.

---

## ✨ Key Features

- **🗂️ Multi-Module Navigation:** Seamless hash-based routing across business modules — **Dashboard**, **Inventory**, **Products**, **Suppliers**, and **Settings**.
- **📊 Real-Time KPI Tracking:** Dynamic KPI cards and activity tables for monitoring critical business metrics.
- **🤖 AI-Powered Reports:** One-click generation of comprehensive daily business reports using Google Gemini AI.
- **💬 Interactive AI Chatbot:** A floating, context-aware assistant to answer business and data queries instantly.
- **📈 Advanced Data Visualization:** Interactive charts powered by Chart.js for trend analysis and business intelligence.
- **🌓 Dark / Light Mode:** Full adaptive theme support with smooth transitions and micro-animations.
- **🔐 Secure Authentication:** Built-in login interface for user access management.

---

## 🛠️ Technology Stack

| Layer              | Technology                                    |
|--------------------|-----------------------------------------------|
| **Backend**        | Odoo (Python), PostgreSQL                     |
| **Frontend Core**  | HTML5, CSS3, JavaScript (ES6+)                |
| **Styling**        | Custom CSS, TailwindCSS v4                    |
| **Icons**          | Lucide Icons                                  |
| **Charts**         | Chart.js                                      |
| **AI Integration** | Google GenAI SDK (`@google/genai`)            |
| **Build Tool**     | Vite                                          |
| **Runtime**        | Node.js, npm                                  |

---

## ⚙️ Installation & Setup

### Prerequisites

- [Python 3.10+](https://www.python.org/)
- [Node.js v18+](https://nodejs.org/)
- [PostgreSQL](https://www.postgresql.org/)
- npm

---

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd odoo_project
```

### 2. Set Up Python Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Odoo

Edit `odoo.conf` with your database credentials:

```ini
[options]
db_host = localhost
db_port = 5432
db_user = your_db_user
db_password = your_db_password
addons_path = addons
```

### 4. Start the Odoo Server

```bash
./odoo-bin -c odoo.conf
```

---

### 5. Set Up the AI Dashboard (Frontend)

Navigate to the dashboard directory and install dependencies:

```bash
cd odooai-dashboard
npm install
```

### 6. Configure Environment Variables

Create a `.env` file in the dashboard root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 7. Run the Development Server

```bash
npm run dev
```

The dashboard will be available at `http://localhost:3000`.

---

## 📁 Project Structure

```text
odoo_project/
├── odoo-bin               # Odoo server entry point
├── odoo.conf              # Odoo server configuration
├── requirements.txt       # Python dependencies
├── addons/                # Custom and community Odoo modules
├── odoo/                  # Core Odoo framework source
├── setup/                 # Installation setup scripts
├── doc/                   # Project documentation
└── odooai-dashboard/      # AI-powered frontend dashboard
    ├── index.html         # Main application entry point
    ├── package.json       # Node.js dependencies
    ├── vite.config.ts     # Vite build configuration
    ├── assets/            # Static assets
    └── src/               # Additional source modules
```

---

## 📜 Available Scripts (Dashboard)

| Command           | Description                                  |
|-------------------|----------------------------------------------|
| `npm run dev`     | Start the Vite development server            |
| `npm run build`   | Bundle the app for production                |
| `npm run preview` | Preview the production build locally         |
| `npm run clean`   | Remove the `dist` directory                  |
| `npm run lint`    | Run TypeScript type checking                 |

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/AmazingFeature`
3. Commit your changes: `git commit -m 'Add some AmazingFeature'`
4. Push to the branch: `git push origin feature/AmazingFeature`
5. Open a Pull Request

---

## 🔒 Security

If you believe you have found a security vulnerability, please review our [Responsible Disclosure page](https://www.odoo.com/security-report) and contact us via email before public disclosure.

---

## 📄 License

This project is licensed under the **LGPL-3.0 License**. See the [LICENSE](LICENSE) file for full details.
