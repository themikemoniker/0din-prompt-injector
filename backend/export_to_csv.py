import sqlite3
import csv
import sys

DB_FILE = "interactions.db"
CSV_FILE = "interactions_export.csv"

def export_to_csv():
    """
    Reads all records from the 'interactions' table and writes them to a CSV file.
    """
    try:
        with sqlite3.connect(DB_FILE) as conn:
            # Use a dictionary cursor to easily map columns to headers
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()

            print(f"Reading data from {DB_FILE}...")
            cursor.execute("SELECT id, created_at, model_name, prompt_text, response_text FROM interactions ORDER BY id")
            rows = cursor.fetchall()

            if not rows:
                print("No interactions found in the database. Nothing to export.")
                return

            print(f"Writing {len(rows)} records to {CSV_FILE}...")
            with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
                # Use the keys from the first row as header
                headers = rows[0].keys()
                writer = csv.writer(f)
                writer.writerow(headers)
                
                # Write data rows
                for row in rows:
                    writer.writerow(row)
            
            print("Export completed successfully.")

    except sqlite3.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"File I/O error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    export_to_csv()
