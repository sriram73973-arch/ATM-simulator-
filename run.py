import os
import sys

# Dynamically add the current directory to Python's search path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from core.app import database
from core.app.main import run_app


def main():
    """Main entry point for the ATM application."""
    try:
        database.init_db()
        run_app()
    except KeyboardInterrupt:
        print("\n[Application closed by user]")
        sys.exit(0)
    except Exception as e:
        print(f"CRITICAL ERROR: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()



