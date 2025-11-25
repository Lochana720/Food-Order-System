"""
Initialize minimal SQLite databases and tables for the Online Food Ordering app.
Run this once from the project root before starting `proj.py`.
"""
import sqlite3
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

def create_members_db(path):
    conn = sqlite3.connect(path)
    cur = conn.cursor()

    # Customers
    cur.execute('''
    CREATE TABLE IF NOT EXISTS customers(
        username TEXT PRIMARY KEY,
        password TEXT
    )
    ''')

    # Managers
    cur.execute('''
    CREATE TABLE IF NOT EXISTS managers(
        username TEXT PRIMARY KEY,
        password TEXT,
        filename TEXT,
        place TEXT,
        location TEXT,
        phone TEXT,
        start TEXT,
        stop TEXT
    )
    ''')

    # Messages
    cur.execute('''
    CREATE TABLE IF NOT EXISTS messages(
        username TEXT,
        subject TEXT,
        message TEXT
    )
    ''')

    # Search temporary results
    cur.execute('''
    CREATE TABLE IF NOT EXISTS search(
        item TEXT,
        def TEXT,
        price INTEGER,
        category TEXT,
        place TEXT,
        rest TEXT,
        dish_image TEXT
    )
    ''')

    # Rating
    cur.execute('''
    CREATE TABLE IF NOT EXISTS rating(
        place TEXT,
        rest TEXT,
        username TEXT,
        stars INTEGER
    )
    ''')

    # Reviews
    cur.execute('''
    CREATE TABLE IF NOT EXISTS reviews(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        rest TEXT,
        place TEXT,
        date TEXT,
        rating INTEGER,
        review TEXT
    )
    ''')

    # Most ordered
    cur.execute('''
    CREATE TABLE IF NOT EXISTS most_ordered(
        place TEXT,
        rest TEXT,
        item TEXT,
        orders INTEGER,
        dish_image TEXT,
        price INTEGER
    )
    ''')

    # Approval (for manager signups)
    cur.execute('''
    CREATE TABLE IF NOT EXISTS approval(
        username TEXT,
        password TEXT,
        filename TEXT,
        place TEXT,
        location TEXT,
        phone TEXT,
        start TEXT,
        stop TEXT
    )
    ''')

    # Feedback
    cur.execute('''
    CREATE TABLE IF NOT EXISTS feedback(
        place TEXT,
        rest TEXT,
        username TEXT,
        message TEXT
    )
    ''')

    # Notification
    cur.execute('''
    CREATE TABLE IF NOT EXISTS notification(
        place TEXT,
        rest TEXT,
        message TEXT
    )
    ''')

    # Response (admin/manager responses). Some code inserts with 3 cols, some with 4 cols (sub present).
    cur.execute('''
    CREATE TABLE IF NOT EXISTS response(
        username TEXT,
        sub TEXT,
        message TEXT,
        sender TEXT
    )
    ''')

    conn.commit()

    # Insert a demo customer and a demo manager (so homepage_customer and search routes have something)
    try:
        cur.execute("INSERT OR IGNORE INTO customers(username,password) VALUES(?,?)", ('testuser','testpass'))
        cur.execute("INSERT OR IGNORE INTO managers(username,password,filename,place,location,phone,start,stop) VALUES(?,?,?,?,?,?,?,?)",
                    ('demo_rest','demo_pass','TLY_demo_rest.jpg','TLY','Demo Location','1234567890','09:00','21:00'))
        conn.commit()
    except Exception as e:
        print('Warning: could not insert demo data into members.db:', e)

    conn.close()


def create_place_db(path, sample_rest_name=None):
    conn = sqlite3.connect(path)
    cur = conn.cursor()

    # No global schema required here, but create a sample restaurant table if requested
    if sample_rest_name:
        cur.execute(f'''
        CREATE TABLE IF NOT EXISTS {sample_rest_name}(
            item TEXT NOT NULL,
            def TEXT,
            price INTEGER NOT NULL,
            category TEXT,
            dish_image TEXT
        )
        ''')
        # Insert a demo dish
        cur.execute(f"INSERT OR IGNORE INTO {sample_rest_name}(item,def,price,category,dish_image) VALUES(?,?,?,?,?)",
                    ('Sample Dish','Tasty sample',120,'veg','TLY_demo_rest_Sample Dish.jpg'))

    conn.commit()
    conn.close()


if __name__ == '__main__':
    print('Initializing databases...')
    root = ROOT
    members_db = os.path.join(root, 'members.db')
    tly_db = os.path.join(root, 'TLY.db')
    kannur_db = os.path.join(root, 'KANNUR.db')
    calicut_db = os.path.join(root, 'CALICUT.db')

    create_members_db(members_db)
    # Create a sample restaurant table named `demo_rest` in TLY so menu routes can show something
    create_place_db(tly_db, sample_rest_name='demo_rest')
    create_place_db(kannur_db)
    create_place_db(calicut_db)

    print('Databases initialized:')
    print(' -', members_db)
    print(' -', tly_db)
    print(' -', kannur_db)
    print(' -', calicut_db)
    print('\nDone. Now run the app with `python proj.py` (after installing requirements in a venv).')
