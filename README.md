# OdooAI Dashboard - Business Intelligence

[![Build Status](https://runbot.odoo.com/runbot/badge/flat/1/master.svg)](https://runbot.odoo.com/runbot)
[![Tech Doc](https://img.shields.io/badge/master-docs-875A7B.svg?style=flat&colorA=8F8F8F)](https://www.odoo.com/documentation/master)
[![Help](https://img.shields.io/badge/master-help-875A7B.svg?style=flat&colorA=8F8F8F)](https://www.odoo.com/forum/help-1)

---

## Overview

The OdooAI Dashboard is a sophisticated Business Intelligence application built to enhance the Odoo ecosystem. It delivers comprehensive insights and AI-driven analytics through a high-performance, dark-mode-optimized interface. The dashboard features deep integration with Google Gemini AI for automated reporting and real-time business query resolution via an intelligent chatbot.

---

## Key Features

- **Multi-Module Navigation:** Efficient hash-based routing across essential business modules: Dashboard, Inventory, Products, Suppliers, and Settings.
- **Real-Time KPI Monitoring:** Dynamic key performance indicator (KPI) tracking with automated updates and detailed activity logs.
- **AI-Driven Analytics:** Automated generation of comprehensive business intelligence reports powered by Google Gemini AI.
- **Context-Aware AI Assistant:** Integrated chatbot providing instantaneous, data-driven responses to business inquiries.
- **Data Visualization:** Advanced, interactive charting solutions utilizing Chart.js for trend analysis and strategic planning.
- **Adaptive Theme Engine:** Professional Dark and Light mode support featuring smooth transitions and optimized user experience.
- **Authentication Framework:** Secure access management with a dedicated authentication interface.

---

## Technical Specifications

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

## Installation and Deployment

### Prerequisites

- [Python 3.10+](https://www.python.org/)
- [Node.js v18+](https://nodejs.org/)
- [PostgreSQL](https://www.postgresql.org/)
- npm

---

### 1. Repository Acquisition

```bash
git clone <repository-url>
cd odoo_project
```

### 2. Environment Configuration (Python)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Odoo Server Configuration

Update the `odoo.conf` file with the appropriate database credentials and configuration parameters:

```ini
[options]
db_host = localhost
db_port = 5432
db_user = your_db_user
db_password = your_db_password
addons_path = addons
```

### 4. Service Execution (Odoo)

```bash
./odoo-bin -c odoo.conf
```

---

### 5. Frontend Application Setup

Navigate to the dashboard directory to initialize the Node.js environment:

```bash
cd odooai-dashboard
npm install
```

### 6. Environment Variables

Configure the required API keys in a `.env` file located in the dashboard root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 7. Development Server Execution

```bash
npm run dev
```

The application interface will be accessible at `http://localhost:3000`.

---

## Project Architecture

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

## Build and Maintenance Scripts

| Command           | Description                                  |
|-------------------|----------------------------------------------|
| `npm run dev`     | Initialize the Vite development environment  |
| `npm run build`   | Generate production-ready distribution assets|
| `npm run preview` | Locally preview the production build         |
| `npm run clean`   | Remove build artifacts                       |
| `npm run lint`    | Execute TypeScript validation and linting    |

---

## Contribution Guidelines

1. Fork the repository
2. Create a dedicated feature branch (`git checkout -b feature/name`)
3. Commit your modifications (`git commit -m 'Descriptive commit message'`)
4. Push to the remote branch (`git push origin feature/name`)
5. Submit a Pull Request for review

---

## Security Policy

Security is a high priority. If you identify a potential vulnerability, please refer to our [Security Reporting Guidelines](https://www.odoo.com/security-report) and contact us directly for responsible disclosure.

---

## License

This software is distributed under the **LGPL-3.0 License**. Detailed licensing information is available in the [LICENSE](LICENSE) file.
