from serpapi import GoogleSearch
from dotenv import load_dotenv
from datetime import datetime
import os
import csv

load_dotenv('.env.local')
serapi_api_key = os.getenv("SERAPI_API_KEY")

def __parse_google_finance_date(date_str: str) -> str:
    """Ubah 'Dec 11 2020, 04:00 PM UTC+07:00' → '2020-12-11'"""
    date_part = date_str.split(',')[0]  # Ambil "Dec 11 2020"
    dt = datetime.strptime(date_part, "%b %d %Y")
    return dt.strftime("%Y-%m-%d")

def fetch_data_google_finance(symbol: str, filename: str, window: str = "5Y"):
    """
    Ambil data harga saham dari Google Finance via SerpAPI dan simpan ke file CSV.
    
    :param symbol: Simbol saham dalam format Google Finance, contoh: "IDX:COMPOSITE", "IDX:BBCA"
    :param filename: Nama file CSV output (misal: "bbca.csv")
    :param window: Rentang waktu data (misal: "1Y", "5Y", "MAX"). Default: "5Y"
    """
    # Buat folder 'raw_data' jika belum ada
    output_dir = "raw_data"
    os.makedirs(output_dir, exist_ok=True)
    full_path = os.path.join(output_dir, filename)

    params = {
        "engine": "google_finance",
        "q": symbol,
        "window": window,
        "api_key": serapi_api_key
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    try:
        timeline = results['graph']
        with open(full_path, mode="w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=['datetime', 'price'])
            writer.writeheader()
            for point in timeline:
                clean_date = __parse_google_finance_date(point['date'])
                writer.writerow({
                    'datetime': clean_date,
                    'price': point['price']
                })
        print(f"✅ Data untuk '{symbol}' berhasil disimpan ke '{full_path}'")
    except KeyError:
        print(f"⚠️  Time series tidak ditemukan untuk simbol: {symbol}")
    except Exception as e:
        print(f"❌ Error saat memproses {symbol}: {e}")


if __name__ == "__main__":
    # Contoh penggunaan
    fetch_data_google_finance("COMPOSITE:IDX", "ihsg.csv")
    fetch_data_google_finance("BBCA:IDX", "bbca.csv")
    fetch_data_google_finance("TLKM:IDX", "tlkm.csv")
    fetch_data_google_finance("BBRI:IDX", "bbri.csv")
    fetch_data_google_finance("ASII:IDX", "asii.csv")
    fetch_data_google_finance("BTC-IDR", "btc_idr.csv")
    fetch_data_google_finance("ETH-IDR", "eth_idr.csv")
    fetch_data_google_finance("SOL-IDR", "sol`_idr.csv")

