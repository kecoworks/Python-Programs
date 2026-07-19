import os
import time
from datetime import datetime

# Interstellar release date (starting point)
start_date = datetime(2014, 11, 7)

def clear_screen():
    # clear terminal (works on both Windows and Linux/Mac)
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    now = datetime.now()
    diff = now - start_date   #subtracts the current date from the start date

    # Earth time
    total_days = diff.days
    years = total_days / 365.25

    # Miller planet calculation (1 hr there = 7 years here)
    total_hours = diff.total_seconds() / 3600
    miller_time = total_hours / (7 * 365.25 * 24)

    # convert the time into as miller hr, min, sec
    mh = int(miller_time)
    mm = int((miller_time * 60) % 60)
    ms = int((miller_time * 3600) % 60)

    clear_screen()

    print("=" * 40)
    print("        MILLER TIME TRACKER")
    print("=" * 40)
    print("Current Date :", now.strftime("%d-%m-%y"))
    print("Current Time :", now.strftime("%H:%M:%S"))
    print("-" * 40)
    print("Earth Time Passed :")
    print("Years :", round(years, 2))
    print("Days  :", total_days)
    print("\nMiller Planet Time :")
    print(f"{mh} h {mm} m {ms} s")
    print("-" * 40)

    # time until next Miller minute
    m_sec_left = 60 - ms
    earth_sec = m_sec_left * 61362   # 1 Miller sec - 61362 Earth sec

    # convert into days, hours, minutes
    d = int(earth_sec // 86400)# Here 86400 = 24(hrs) * 3600(1hr in secs)
    h = int((earth_sec % 86400) // 3600)
    m = int((earth_sec % 3600) // 60)

    print(f"Next Miller Minute in : {m_sec_left} Miller seconds")
    print(f"Wait on Pl.Earth        : {d} days, {h} hours, {m} mins")

    print("=" * 40)

    time.sleep(60)   # update every minute
    # In here 1 Min in Miller is 42 .6 days (1022.7 hrs) in Earth)
    # One sec in Miller is 0.71 day such as 17.04 hrs in Earth)
    # For Full concept , Refer the notes that i have Attatched in a file format.
