from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a secure key in production

# MySQL connection helper
def get_db_connection():
    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='Shaurya12',
        database='shoponline'
    )
    return conn

# Home page: show all products
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM products')
    products = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', products=products)

# Add product to cart
@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    cart = session.get('cart', [])
    cart.append(product_id)
    session['cart'] = cart
    return redirect(url_for('index'))

# View cart
@app.route('/cart')
def cart():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cart_items = []
    total = 0
    for pid in session.get('cart', []):
        cursor.execute('SELECT * FROM products WHERE id = %s', (pid,))
        product = cursor.fetchone()
        if product:
            cart_items.append(product)
            total += float(product['price'])
    cursor.close()
    conn.close()
    return render_template('cart.html', cart_items=cart_items, total=total)

# Checkout and place order with customer details
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        name = request.form['name']
        contact = request.form['contact']
        address = request.form['address']
        model = request.form['model']
        quality = request.form['quality']
        size = request.form['size']
        color = request.form['color']
        variant = request.form['variant']
        payment_method = request.form['payment_method']

        conn = get_db_connection()
        cursor = conn.cursor()

        # Insert customer
        cursor.execute(
            'INSERT INTO customers (name, contact, address) VALUES (%s, %s, %s)',
            (name, contact, address)
        )
        customer_id = cursor.lastrowid

        # Insert orders
        for pid in session.get('cart', []):
            cursor.execute('''
                INSERT INTO orders 
                (product_id, customer_id, model, quality, size, color, variant, payment_method) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ''', (pid, customer_id, model, quality, size, color, variant, payment_method))

        conn.commit()
        cursor.close()
        conn.close()
        session['cart'] = []
        return redirect(url_for('orders'))

    return render_template('checkout.html')

# View orders
@app.route('/orders')
def orders():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
        SELECT o.id, p.name AS product_name, p.price, 
               c.name AS customer_name, c.contact, c.address,
               o.model, o.quality, o.size, o.color, o.variant, o.payment_method
        FROM orders o
        JOIN products p ON o.product_id = p.id
        JOIN customers c ON o.customer_id = c.id
    ''')
    orders = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('orders.html', orders=orders)

# Run the app
if __name__ == '__main__':
    app.run(debug=True)