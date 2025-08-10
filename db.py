import aiosqlite

db_name = "database.db"


async def db_init():
    async with aiosqlite.connect(db_name) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            telegram_id INTEGER UNIQUE NOT NULL,
            username TEXT,
            language TEXT DEFAULT ru,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        await db.commit()


async def add_user_to_db(telegram_id: int, username: str):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("INSERT OR IGNORE INTO users(telegram_id, username) VALUES (?, ?);",
                         (telegram_id, username))
        await db.commit()


async def get_users_count():
    async with aiosqlite.connect(db_name) as db:
        async with db.execute("SELECT COUNT(*) FROM users") as cursor:
            row = await cursor.fetchone()
            count = row[0]

            return count


async def get_user_language(telegram_id: int):
    async with aiosqlite.connect(db_name) as db:
        async with db.execute("SELECT language FROM users WHERE telegram_id = ?", (telegram_id,)) as cursor:
            row = await cursor.fetchone()
            language = row[0]

            return language


async def change_user_language(telegram_id: int, new_language: str):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("UPDATE users SET language = ? WHERE telegram_id = ?", (new_language, telegram_id))
        await db.commit()


async def get_all_users_ids():
    async with aiosqlite.connect(db_name) as db:
        async with db.execute("SELECT telegram_id FROM users") as cursor:
            rows = await cursor.fetchall()
            user_ids = [row[0] for row in rows]
            print(user_ids)
            return user_ids


async def add_table_wishes():
    async with aiosqlite.connect(db_name) as db:
        await db.execute("CREATE TABLE IF NOT EXISTS wishes(last_wish_ru TEXT, last_wish_en TEXT);")
        await db.commit()


async def update_last_wish(new_wish_ru, new_wish_en):
    async with aiosqlite.connect(db_name) as db:
        await db.execute("UPDATE wishes SET last_wish_ru = ?, last_wish_en = ?", (new_wish_ru, new_wish_en))
        await db.commit()


async def get_last_wish():
    async with aiosqlite.connect(db_name) as db:
        async with db.execute("SELECT last_wish_ru, last_wish_en FROM wishes") as cursor:
            rows = await cursor.fetchone()
            last_wish_ru, last_wish_en = rows[0], rows[1]

            return last_wish_ru, last_wish_en


async def init_wish():
    async with aiosqlite.connect(db_name) as db:
        await db.execute("""
            INSERT INTO wishes (last_wish_ru, last_wish_en)
            SELECT '', '' WHERE NOT EXISTS (SELECT 1 FROM wishes)
        """)
        await db.commit()

