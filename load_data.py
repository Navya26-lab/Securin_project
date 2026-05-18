import json
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Navya26@",   
    database="recipes_db"
)

cursor = conn.cursor()

def clean_number(value):
    if value is None or value == "NaN":
        return None
    try:
        return float(value)
    except:
        return None

with open("US_recipes_null.json", "r", encoding="utf-8") as file:
    data = json.load(file)

recipes_list = list(data.values())

for recipe in recipes_list:

    query = """
        INSERT INTO recipes (
            cuisine, title, rating, prep_time,
            cook_time, total_time, description,
            nutrients, serves
        )
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        recipe.get("cuisine"),
        recipe.get("title"),
        clean_number(recipe.get("rating")),
        clean_number(recipe.get("prep_time")),
        clean_number(recipe.get("cook_time")),
        clean_number(recipe.get("total_time")),
        recipe.get("description"),
        json.dumps(recipe.get("nutrients")),
        recipe.get("serves")
    )

    cursor.execute(query, values)

conn.commit()
cursor.close()
conn.close()

print(" All recipes inserted successfully!")