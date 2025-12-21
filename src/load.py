# load to database
import os
import csv
from urllib.parse import urlparse
import glob
from pathlib import Path

def __connection_with_postgresdb(db_url:str):
    try:
        import psycopg2
        return psycopg2.connect(db_url)
    except ImportError:
        return ImportError("psycopg2 not installed. Run: pip install psycopg2-binary")
    except Exception as e:
        raise ConnectionError(f"Failed to connect to Postgres: {e}")


def __connection_with_mysql(db_url:str):
    try:
        import mysql.connector
        parsed = urlparse(db_url)
        conn = mysql.connector.connect(
            host=parsed.hostname or "localhost",
            port=parsed.port or 3306,
            user=parsed.username,
            password=parsed.password,
            database=parsed.path.lstrip("/")
        )
        return conn
    except ImportError:
        msg = "Mysql-connector-python not installed. Run pip install mysql-connector-python"
        raise ImportError(msg)
    except Exception as e:
        raise ConnectionError(f"Failed to connect to MySQL: {e}")

def __get_db_type(db_url:str):
    scheme = urlparse(db_url).scheme.lower()
    if scheme in ("postgresql", "postgres"):
        return "postgresql"
    elif scheme in ("mysql", "mysql2"):
        return "mysql"
    else:
        raise ValueError(f"Database tidak didukung: {scheme}")


def get_connection(db_url:str):
    """Fungsi utama: kembalikan koneksi sesuai jenis database di DATABASE_URL."""
    parsed = urlparse(db_url)
    scheme = parsed.scheme.lower()

    if scheme in ("postgresql", "postgres"):
        return __connection_with_postgresdb(db_url)
    elif scheme in ("mysql", "mysql2"):
        return __connection_with_mysql(db_url)
    else:
        raise ValueError(f"Unsupported database scheme: {scheme}")
    


def load_csv_file_to_db(db_url):
    csv_files = glob.glob(os.path.join("raw_data", "*.csv"))

    if not csv_files:
        print("⚠️ Tidak ada file CSV ditemukan di folder 'raw_data'")
        return

    conn = get_connection()
    cursor = conn.cursor()
    db_type = __get_db_type(db_url)  # ambil sekali saja

    try:
        for csv_file_path in csv_files:
            # 🔹 Ambil nama tabel dari nama file (INI YANG DIPERBAIKI)
            table_name = Path(csv_file_path).stem
            print(f"🔄 Memproses: {csv_file_path} → tabel '{table_name}'")

            # Baca header
            with open(csv_file_path, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                headers = next(reader)

            # Buat tabel
            if db_type == "postgresql":
                columns_def = ', '.join([f'"{col}" TEXT' for col in headers])
                create_sql = f'CREATE TABLE IF NOT EXISTS "{table_name}" ({columns_def});'
            else:  # mysql
                columns_def = ', '.join([f'`{col}` TEXT' for col in headers])
                create_sql = f'CREATE TABLE IF NOT EXISTS `{table_name}` ({columns_def});'

            cursor.execute(create_sql)

            # Baca data dan insert — HARUS DI DALAM LOOP!
            with open(csv_file_path, 'r', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader)  # skip header
                rows = list(reader)

                if db_type == "postgresql":
                    from psycopg2.extras import execute_values
                    execute_values(
                        cursor,
                        f'INSERT INTO "{table_name}" VALUES %s',
                        rows
                    )
                else:  # mysql
                    placeholders = ', '.join(['%s'] * len(headers))
                    insert_sql = f"INSERT INTO `{table_name}` VALUES ({placeholders})"
                    cursor.executemany(insert_sql, rows)

            conn.commit()
            print(f"✅ Berhasil memuat {csv_file_path} ke tabel '{table_name}'")

    except Exception as e:
        print(f"❌ Error saat memproses {csv_file_path}: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()




if __name__ == "__main__":
    # Coba koneksi dulu
    from dotenv import load_dotenv
    import os
    load_dotenv(".env.local")
    DB_URL = os.getenv("DATABASE_URL")
    conn = get_connection(DB_URL)
    print("✅ Koneksi ke database berhasil!")
    conn.close()

    # Lalu muat semua CSV
    # load_csv_file_to_db(DB_URL)