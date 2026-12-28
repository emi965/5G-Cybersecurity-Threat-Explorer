## Project Overview

An interactive cybersecurity dashboard designed to help users
understand 5G network architecture, explore security threats,
identify vulnerable network components, and learn about
potential detection and mitigation strategies.

It draws on publicly available resources, including the
MITRE ATT&CK and MITRE FiGHT frameworks.


## Project Structure

```text
5g-threat-explorer/
│
├── data/
│   ├── network_functions.json
│   └── threats.json
│
├── screenshots/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python 3
- Git
- A web browser

### Step 1: Clone the repository

```bash
git clone https://github.com/emi965/5g-threat-explorer.git
cd 5g-threat-explorer
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Run the application

```bash
python -m streamlit run app.py
```

Open the following address in your browser:

http://localhost:8501