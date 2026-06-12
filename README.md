 ## Interactive ATM Application

An enterprise-ready, modular console-based Automated Teller Machine (ATM) simulator engineered with Python. This application demonstrates robust Object-Oriented Programming (OOP) design patterns, comprehensive exception handling boundaries, clean separation of concerns, and data persistence using an SQLite transactional database.

---

##  Project Architecture & File System

```text
peacock_hen/
├── core/                   # Main application package boundary
│   ├── __init__.py         # Promotes 'core' directory to a discoverable Python package
│   ├── database.py         # Data Access Object (DAO) tier; maps SQL commands to Python
│   ├── main.py             # Controller & View layer; coordinates interactive CLI engine
│   ├── modules1.py         # Domain Model layer; houses core 'ATMAccount' business rules
│   ├── modules2.py         # Service extension tier; accommodates supplementary financial rules
│   └── utils.py            # Shared cross-cutting concerns (string masks, input parsers)
├── specs/                  # Component test suites, execution assertions, mock templates
├── .gitignore              # Specifies intentionally untracked files to ignore
├── README.md               # Architectural documentation and run-book (this file)
├── requirements.txt        # Exact third-party library dependencies pinned to build versions
├── run.py                  # Single-Responsibility root bootstrap entry script
└── transac.db              # Relational SQLite database file managing persistent application state

1. Development Environment Standard
Ensure your local development infrastructure runs Python 3.10 or higher.

2. Virtual Environment Activation
Navigate to your local root project working path context and launch the relevant environment worker:
# Windows Native PowerShell Platform
.\.venv\Scripts\Activate.ps1

# UNIX / Apple macOS Zsh/Bash Terminal Systems
source .venv/bin/activate

3. Dependency Resolution
Synchronize third-party packages against the locking manifest blueprint file
pip install --upgrade pip
pip install -r requirements.txt

4. Running the Main Simulator Entrypoint
Initialize the core loop runtime engine by executing the dedicated bootstrap file from the absolute directory root:
python run.py

