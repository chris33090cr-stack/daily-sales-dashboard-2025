import json, os, sys
from datetime import datetime

FILE = os.path.join(os.path.expanduser("~"), "sales_dashboard_2025.json")

def load():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    # First-time setup
    return {"total": 0, "goal": 10000, "history": {}, "streak": 0, "today": "", "last_sale_date": ""}

def save(d):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2)

data = load()
today = datetime.now().strftime("%Y-%m-%d")

# Reset day if needed
if data.get("today") != today:
    if data["today"]:
        data["history"][data["today"]] = data["total"]
    data["today"] = today
    yesterday = (datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d")
    if data.get("last_sale_date") == yesterday:
        data["streak"] += 1
    else:
        data["streak"] = 1 if data.get(today, 0) > 0 else 0
    data["last_sale_date"] = today
    save(data)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def draw():
    clear()
    print("═" * 64)
    print("           DAILY SALES DASHBOARD 2025           ".center(64))
    print("═" * 64)
    goal = data.get("goal", 10000)
    progress = min(data["total"] / goal, 1.0)
    bar = "█" * int(36 * progress) + "░" * int(36 * (1-progress))
    print(f"GOAL ${goal:,} → {bar} {progress:.1%}".center(64))
    print()
    print(f"TOTAL EARNINGS EVER      ${data['total']:,}".center(64))
    print(f"TODAY ({today})          ${data.get(today, 0):,}".center(64))
    print(f"FIRE STREAK              {data['streak']} day{'s' if data['streak']!=1 else ''} ".center(64))
    print()
    print("─" * 64)

while True:
    draw()
    print("\nNew sale amount (or press Enter to quit): $", end="")
    sale = input().strip()
    if not sale:
        draw()
        print("\nDashboard closed – go crush tomorrow! ".center(64))
        break
    try:
        amount = float(sale)
        data["total"] += amount
        data[today] = data.get(today, 0) + amount
        data["last_sale_date"] = today
        if data.get(today, 0) == amount:  # first sale today
            data["streak"] = data.get("streak", 0) + 1 if data.get("last_sale_date") == (datetime.now() - datetime.timedelta(days=1)).strftime("%Y-%m-%d") else 1
        save(data)
        draw()
        print(f"SALE ADDED +${amount:,.2f} ".center(64))
    except:
        print("Please type a number (e.g. 127.50)")

input("\nPress Enter to close...")