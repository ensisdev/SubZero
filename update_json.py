import sqlite3
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "subzero.db")
JSON_PATH = os.path.join(BASE_DIR, "data.json")

def update_json():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Abonelikleri çek
    cursor.execute("SELECT * FROM subscriptions")
    subscriptions = []
    for sub in cursor.fetchall():
        sub_dict = dict(sub)
        
        # Bu aboneliğe ait alternatifleri çek
        cursor.execute("SELECT * FROM alternatives WHERE subscription_id = ?", (sub_dict["id"],))
        alternatives = [dict(alt) for alt in cursor.fetchall()]
        
        # JSON yapısına uygun formata dönüştür
        sub_data = {
            "id": sub_dict["id"],
            "name": sub_dict["name"],
            "category": sub_dict["category"],
            "subscriptionCost": {
                "period": sub_dict["period"],
                "amount": {
                    "USD": sub_dict["cost_usd"],
                    "TRY": sub_dict["cost_try"]
                }
            },
            "alternatives": [
                {
                    "name": alt["name"],
                    "type": alt["type"],
                    "cost": {
                        "USD": alt["cost_usd"],
                        "TRY": alt["cost_try"]
                    },
                    "link": alt["link"]
                } for alt in alternatives
            ]
        }
        subscriptions.append(sub_data)

    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(subscriptions, f, indent=2, ensure_ascii=False)
    
    conn.close()
    print(f"Başarılı: {JSON_PATH} SQLite verileriyle güncellendi.")

if __name__ == "__main__":
    update_json()
