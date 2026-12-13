"""Create appointments.json with random sample appointmentsss!."""
import argparse
import os
import random
from datetime import date, timedelta

from app import DATA_FILE, add_appointment, save_data

NAMES = ["Ayesha Khan", "Bilal Ahmed", "Sara Malik", "Hamza Ali", "Fatima Noor",
         "Usman Tariq", "Zainab Raza", "Omar Sheikh", "Hira Siddiqui", "Daniyal Shah"]


def main():
    parser = argparse.ArgumentParser(description="Generate sample appointments.")
    parser.add_argument("--force", action="store_true", help="overwrite existing data")
    args = parser.parse_args()

    if os.path.exists(DATA_FILE) and not args.force:
        print("appointments.json already exists. Use --force to overwrite it.")
        return

    data = {"next_id": 1, "appointments": []}
    for name in random.sample(NAMES, 8):
        day = date.today() + timedelta(days=random.randint(1, 30))
        time = f"{random.randint(9, 16):02d}:{random.choice(['00', '30'])}"
        # These are the sample emailssss :).
        email = name.lower().replace(" ", ".") + "@example.com"
        add_appointment(data, name, day.isoformat(), time, email)

    save_data(data)
    print(f"Saved {len(data['appointments'])} sample appointments to appointments.json.")


if __name__ == "__main__":
    main()
