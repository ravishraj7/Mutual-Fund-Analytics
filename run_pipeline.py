"""
Run the Mutual Fund Analytics data preparation and database pipeline.

Usage:
    python run_pipeline.py

This script runs the existing project stages in order:
1. Clean and prepare source datasets.
2. Create the SQLite database schema.
3. Load cleaned datasets into the database.

To start the dashboard after the pipeline:
    streamlit run dashboard/app.py
"""
from pathlib import Path
import subprocess
import sys

PROJECT_DIR = Path(__file__).resolve().parent

def run_step(label: str, script: str) -> None:
    """Run one project script and stop if it returns an error."""
    script_path = PROJECT_DIR / script
    if not script_path.exists():
        raise FileNotFoundError(f"Required script was not found: {script_path}")
    print(f"\n{'=' * 60}\n{label}\n{'=' * 60}")
    subprocess.run([sys.executable, str(script_path)], cwd=PROJECT_DIR, check=True)

def main() -> None:
    """Execute the data cleaning and SQLite loading workflow."""
    steps = [
        ("Step 1: Data cleaning", "data_cleaning.py"),
        ("Step 2: Create SQLite database", "sql/create_database.py"),
        ("Step 3: Load cleaned data into SQLite", "sql/load_database.py"),
    ]
    for label, script in steps:
        run_step(label, script)
    print("\nPipeline completed successfully.")
    print("To launch the dashboard, run: streamlit run dashboard/app.py")

if __name__ == "__main__":
    main()
