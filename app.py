from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL
import config

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '1405'
app.config['MYSQL_DB'] = 'library'

mysql = MySQL(app)

@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM books")
    books = cur.fetchall()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET','POST'])
def add_book():
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        price = request.form['price']
        stock = request.form['stock']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO books(title, author, price, total_stock, available_stock) VALUES(%s,%s,%s,%s,%s)",
                    (title, author, price, stock, stock))
        mysql.connection.commit()
        return redirect('/')
    return render_template('add_book.html')

if __name__ == '__main__':
    app.run(debug=True)