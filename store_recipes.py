import sqlite3

# Connect to SQLite database (or create one if it doesn't exist)
conn = sqlite3.connect('recipes.db')
cursor = conn.cursor()

# Create table
cursor.execute('''CREATE TABLE IF NOT EXISTS recipes
                  (title TEXT, ingredients TEXT, instructions TEXT)''')

def save_recipe_to_db(recipe):
    cursor.execute("INSERT INTO recipes (title, ingredients, instructions) VALUES (?, ?, ?)",
                   (recipe['title'], ', '.join(recipe['ingredients']), '\n'.join(recipe['instructions'])))
    conn.commit()

# Save a recipe
save_recipe_to_db(recipe_data)

# Close the connection
conn.close()
