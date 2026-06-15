import logging
import sqlite3
import pandas as pd
from typing import Optional
import sys

# Setup production logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def load_data(file_path: str) -> pd.DataFrame:
    """Loads data from a CSV file.
    
    Args:
        file_path: Path to the CSV source.
        
    Returns:
        pd.DataFrame containing the loaded data.
    """
    logger.info("Loading data from %s...", file_path)
    try:
        df = pd.read_csv(file_path)
        logger.info("Successfully loaded %d rows.", len(df))
        return df
    except FileNotFoundError as e:
        logger.error("Source file not found: %s", file_path)
        raise e
    except Exception as e:
        logger.error("Failed to load data: %s", str(e))
        raise e

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans columns in the dataframe.
    
    Args:
        df: Input DataFrame.
        
    Returns:
        Cleaned DataFrame.
    """
    logger.info("Cleaning and normalizing data columns...")
    df = df.copy()
    if 'email' in df.columns:
        df['email'] = df['email'].astype(str).str.strip().str.lower()
    return df

def save_to_db(df: pd.DataFrame, db_path: str, table_name: str) -> None:
    """Saves dataframe to the target SQLite table.
    
    Args:
        df: DataFrame to save.
        db_path: Path to SQLite DB.
        table_name: Destination table name.
    """
    logger.info("Saving data to DB table '%s'...", table_name)
    conn = None
    try:
        conn = sqlite3.connect(db_path)
        # Use transaction control
        with conn:
            df.to_sql(table_name, conn, if_exists='replace', index=False)
        logger.info("Successfully saved data to database.")
    except sqlite3.Error as e:
        logger.error("Database error occurred: %s", str(e))
        raise e
    finally:
        if conn:
            conn.close()

def main():
    db_path = 'my_data.db'
    source_file = 'data.csv'
    table_name = 'users'
    
    try:
        data = load_data(source_file)
        cleaned = clean_data(data)
        save_to_db(cleaned, db_path, table_name)
        logger.info("Data pipeline executed successfully.")
    except Exception as e:
        logger.critical("Data pipeline execution failed: %s", str(e))
        sys.exit(1)

if __name__ == "__main__":
    main()
