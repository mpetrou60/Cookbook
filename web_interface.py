from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Route to display all recipes
@app.route('/')
def home():
    conn = sqlite3.connect('recipes.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM recipes")
    recipes = cursor.fetchall()
    conn.close()
    return render_template('recipes.html', recipes=recipes)

if __name__ == '__main__':
    app.run(debug=True)
