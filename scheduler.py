import schedule
import time
from etl_pipeline import run_etl

# Jalankan ETL setiap 1 menit (untuk testing)
schedule.every(1).minutes.do(run_etl)

print("Scheduler berjalan...")

while True:
    schedule.run_pending()
    time.sleep(1)

    