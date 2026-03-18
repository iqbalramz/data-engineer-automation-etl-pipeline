import pandas as pd
import glob
import os
import shutil  
import logging

logging.basicConfig(
    filename="C:/Blackgate/Blackgate_Automation_ETL_Pipeline/logs/etl_logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


base_path = "C:/Blackgate/Blackgate_Automation_ETL_Pipeline/data/"
archive_path = "C:/Blackgate/Blackgate_Automation_ETL_Pipeline/archive/"
output_path = "C:/Blackgate/Blackgate_Automation_ETL_Pipeline/processed/output_penjualan.csv"

def run_etl():

    logging.info("Pipeline dimulai")

    files = glob.glob(os.path.join(base_path, "data_penjualan_*.csv"))

    if not files:
        logging.warning("Tidak ada file ditemukan")
        print("Tidak ada file ditemukan")
        return
    
    df_list = []

    for file in files:

        try:
            logging.info(f"Membaca file: {file}")
            print("Membaca:", file)

            df = pd.read_csv(file)
            df_list.append(df)

        except Exception as e:
            logging.error(f"Gagal membaca file {file}: {e}")

    df = pd.concat(df_list, ignore_index=True)

    logging.info(f"Jumlah data awal: {len(df)}")

    # Cleaning
    df["harga"] = pd.to_numeric(df["harga"], errors="coerce")
    df["jumlah"] = pd.to_numeric(df["jumlah"], errors="coerce")

    df["harga"] = df["harga"].fillna(0)
    df["jumlah"] = df["jumlah"].fillna(0)

    df["kategori"] = df["kategori"].str.upper()

    df["total_penjualan"] = df["harga"] * df["jumlah"]

    df = df[df["total_penjualan"] > 0]

    df = df.sort_values(by="total_penjualan", ascending=False)

    logging.info(f"Jumlah data setelah cleaning: {len(df)}")

    df.to_csv(output_path, index=False)

    logging.info("File output berhasil dibuat")

    # Pindahkan file ke archive
    for file in files:

        try:
            filename = os.path.basename(file)
            destination = os.path.join(archive_path, filename)

            shutil.move(file, destination)

            logging.info(f"File dipindah ke archive: {filename}")

        except Exception as e:
            logging.error(f"Gagal memnidahkan file {file}: {e}")

    logging.info("Pipeline selesai")

if __name__ == "__main__":
    run_etl()




