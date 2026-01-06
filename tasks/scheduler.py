import threading
import time
import logging
import requests
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def check_upcoming():
    logger.info("Scheduler elindult...")
    while True:
        try:
            r = requests.get("http://localhost:8000/appointments")

            if r.status_code == 200:
                data = r.json()
                now = datetime.now()
                for a in data:
                    date_str = a["Dátum"]
                    time_str = a["Időpont"]

                    full_str = f"{date_str} {time_str}"
                    try:
                        dt = datetime.strptime(full_str, "%Y-%m-%d %H:%M")

                        if 0 < (dt - now).total_seconds() <= 3600:
                            logger.info(f"ÉRTESÍTÉS: 1 óra múlva időpont: {a['Név']}")
                    except ValueError as e:
                        logger.error(f"Dátum hiba: {e}")

            else:
                logger.warning(f"Backend sus code: {r.status_code}")

        except requests.exceptions.ConnectionError:
            logger.error("Backend offline...")
        except Exception as e:
            logger.error(f"Valami nagyon elromlott: {e}")

        time.sleep(60)


def start_scheduler():
    th = threading.Thread(target=check_upcoming)
    th.daemon = True
    th.start()