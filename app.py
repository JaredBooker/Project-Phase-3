from flask import Flask, render_template
from mysql.connector import connect, Error

app = Flask(__name__)  # ← make sure this is not inside any block

# Database configuration
DB_CONFIG = {
    'host': '127.0.0.1',
    'user': 'root',
    'password': '',
    'database': 'ArlingtonOrganicMarket'
}

db = connect(**DB_CONFIG)

# Function to get connection
def get_db_connection():
    return connect(**DB_CONFIG)

# Test connection (optional)
try:
    conn = get_db_connection()
    if conn.is_connected():
        print("✅ Connected to the database!")
    conn.close()
except Error as e:
    print("❌ Connection failed:", e)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/store')
def store():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM store")
    store = cursor.fetchall()
    cursor.close
    return render_template('store.html')

@app.route('/vendor')
def vendor():
    return render_template('vendor.html')

@app.route('/vendor_store')
def vendor_store():
    return render_template('vendor_store.html')

@app.route('/contract')
def contract():
    return render_template('contract.html')

@app.route('/item')
def item():
    return render_template('item.html')

@app.route('/vendor_item')
def vendor_item():
    return render_template('vendor_item.html')

@app.route('/oldprice')
def oldprice():
    return render_template('oldprice.html')

@app.route('/order')
def order():
    return render_template('order.html')

@app.route('/store_item')
def store_item():
    return render_template('store_item.html')

@app.route('/customer')
def customer():
    return render_template('customer.html')

@app.route('/store_customer')
def store_customer():
    return render_template('store_customer.html')

@app.route('/employee')
def employee():
    return render_template('employee.html')


if __name__ == '__main__':
    app.run(debug=True)
