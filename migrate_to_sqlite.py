import sqlite3
import json
import os

# Mevcut dizini belirle
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "subzero.db")
JSON_PATH = os.path.join(BASE_DIR, "data.json")

def migrate():
    # Mevcut JSON verisini oku
    if not os.path.exists(JSON_PATH):
        print(f"Hata: {JSON_PATH} bulunamadı!")
        return

    with open(JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    # SQLite bağlantısı
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Tabloları temizle ve yeniden oluştur
    cursor.execute("DROP TABLE IF EXISTS alternatives")
    cursor.execute("DROP TABLE IF EXISTS subscriptions")

    cursor.execute("""
        CREATE TABLE subscriptions (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT,
            cost_usd REAL,
            cost_try REAL,
            period TEXT DEFAULT 'monthly'
        )
    """)

    cursor.execute("""
        CREATE TABLE alternatives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subscription_id TEXT,
            name TEXT NOT NULL,
            type TEXT, -- 'free', 'one-time', 'monthly'
            cost_usd REAL,
            cost_try REAL,
            link TEXT,
            FOREIGN KEY (subscription_id) REFERENCES subscriptions (id)
        )
    """)

    # Başlangıç kuru (İleride API ile güncellenebilir)
    USD_TO_TRY = 32.5

    for sub in data:
        # Ana abonelik ekle
        cursor.execute(
            "INSERT INTO subscriptions (id, name, category, cost_usd, cost_try) VALUES (?, ?, ?, ?, ?)",
            (sub["id"], sub["name"], sub["category"], sub["subscriptionCost"]["amount"], sub.get("subscriptionCost", {}).get("amount", 0) * USD_TO_TRY)
        )

        # Alternatifleri ekle
        for alt in sub.get("alternatives", []):
            cursor.execute(
                "INSERT INTO alternatives (subscription_id, name, type, cost_usd, cost_try, link) VALUES (?, ?, ?, ?, ?, ?)",
                (sub["id"], alt["name"], alt["type"], alt["cost"], alt["cost"] * USD_TO_TRY, alt.get("link", ""))
            )

    conn.commit()
    conn.close()
    print(f"Başarılı: {DB_PATH} oluşturuldu ve veriler taşındı.")

if __name__ == "__main__":
    migrate()
