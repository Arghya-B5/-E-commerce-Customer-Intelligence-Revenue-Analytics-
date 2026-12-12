
import pandas as pd
import os
from sqlalchemy import create_engine
import logging
import time

# Create logs directory if it does not exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# Create SQLite database connection
engine = create_engine("sqlite:///inventory.db")


def ingest_db(df, table_name, engine):
    """Ingest the DataFrame into a database table."""
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )


def load_raw_data():
    """Load CSV files and ingest them into the database."""

    start = time.time()

    folder_path = r"C:\Users\arghy\Downloads\data"

    if not os.path.exists(folder_path):
        logging.error(f"Folder not found: {folder_path}")
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    for file in os.listdir(folder_path):

        if file.endswith(".csv"):

            try:
                file_path = os.path.join(folder_path, file)

                df = pd.read_csv(file_path)

                logging.info(f"Ingesting {file} into database")

                print(f"Ingesting {file}: {df.shape}")

                ingest_db(df, file[:-4], engine)

                logging.info(f"Successfully ingested {file}")

            except Exception:
                logging.exception(f"Error ingesting {file}")

    end = time.time()

    total_time = (end - start) / 60

    logging.info("--------------Ingestion Complete--------------")
    logging.info(f"Total Time Taken: {total_time:.2f} minutes")

    print("Ingestion Complete!")
    print(f"Total Time Taken: {total_time:.2f} minutes")



if __name__ == "__main__":
    load_raw_data()