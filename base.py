import aiosqlite as sql



async def create_base():
    
    async with sql.connect('base.db') as sq:
        
        cursor = await sq.cursor()
        
        await cursor.execute("""CREATE TABLE IF NOT EXISTS users(
            
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            
            user_id INTEGER,
            
            prefix TEXT DEFAULT 'user',
            
            created_at TEXT DEFAULT (datetime('now', '+3 hours'))
            
            )""")
        
        await sq.commit()

async def insert_new_user(user_id):
    
    async with sql.connect('base.db') as sq:
        
        cursor = await sq.cursor()
        
        await cursor.execute("INSERT INTO users(user_id) VALUES(?)", (user_id,))
        
        await sq.commit()

async def select_user_prefix(user_id):
    
    async with sql.connect('base.db') as sq:
        
        cursor = await sq.cursor()
        
        await cursor.execute("SELECT prefix FROM users WHERE user_id = ?", (user_id, ))
        
        prefix = await cursor.fetchone()
        
        return prefix

async def give_admin(user_id, prefix = 'admin'):
    
    async with sql.connect('base.db') as sq:
        
        cursor = await sq.cursor()
        
        await cursor.execute("UPDATE users SET prefix = ? WHERE user_id = ?", (prefix, user_id))
        
        await sq.commit()
    

async def select_all_users():
    
    async with sql.connect('base.db') as sq:
        
        cursor = await sq.cursor()
        
        await cursor.execute("SELECT user_id FROM users")
        
        users = await cursor.fetchall()
        
        return users