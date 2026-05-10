# MULE_DATABASE

This repository creates a SQLite mule database and populates it with fake data using the Faker library.

## Project structure

- `main.py`: entry point for running the simulation.
- `config.py`: configuration constants.
- `requirements.txt`: Python dependencies.
- `create_tables.py`: creates SQLite database tables.
- `generate_customers.py`: inserts fake customer records.
- `generate_accounts.py`: inserts fake account records.
- `generate_transactions.py`: inserts fake transaction records.
- `simulate_mule_behavior.py`: orchestrates the full simulation.
- `db.py`: database connection helper.
- `exports/`: CSV export output files.
- `data/`: placeholder folder for additional data.

## Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the generator:
   ```bash
   python main.py
   ```

4. The database file `mule_database.db` will be created in the project root with 25,000 customers, 25,000 accounts, and 25,000 transactions.

## View the database

Run:

```bash
python view_database.py
```

This will print the available tables and preview the first rows from `customers`, `accounts`, and `transactions`.

## Export CSV files

The generated database can be exported to CSV files in the `exports/` folder.

Run:

```bash
python export_to_csv.py
```

Or simply rerun the main script to recreate the database and export CSVs automatically:

```bash
python main.py
```
