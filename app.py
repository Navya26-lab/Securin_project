from flask import Flask,request,jsonify
import requests
import mysql.connector

app=Flask(__name__)

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Navya26@",
        database="recipes_db",
        autocommit=True
    )

@app.route("/api/recipes",methods=["GET"])
def get_items():
    page=int(request.args.get("page",1))
    limit=int(request.args.get("limit",10))
    offset=(page-1)*limit

    conn=get_db()
    cursor=conn.cursor(dictionary=True)

    query="""
    SELECT * FROM recipes
    ORDER BY rating DESC
    LIMIT %s OFFSET %s
    """

    cursor.execute(query,(limit,offset))
    data=cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(data)    

@app.route("/api/recipes/search", methods=["GET"])
def search_recipes():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM recipes WHERE 1=1"
    values = []

    # -------- TITLE (Partial Search) --------
    title = request.args.get("title")
    if title:
        query += " AND title LIKE %s"
        values.append(f"%{title}%")

    # -------- CUISINE (Exact Match) --------
    cuisine = request.args.get("cuisine")
    if cuisine:
        query += " AND cuisine = %s"
        values.append(cuisine)

    # -------- RATING FILTER --------
    rating = request.args.get("rating")
    if rating:
        operator = rating[:2] if rating[:2] in [">=", "<="] else rating[0]
        value = float(rating[len(operator):])

        query += f" AND rating {operator} %s"
        values.append(value)

    # -------- TOTAL TIME FILTER --------
    total_time = request.args.get("total_time")
    if total_time:
        operator = total_time[:2] if total_time[:2] in [">=", "<="] else total_time[0]
        value = int(total_time[len(operator):])

        query += f" AND total_time {operator} %s"
        values.append(value)

    # -------- CALORIES FILTER (From JSON) --------
    calories = request.args.get("calories")
    if calories:
        operator = calories[:2] if calories[:2] in [">=", "<="] else calories[0]
        value = float(calories[len(operator):])

        query += f"""
            AND CAST(
                JSON_UNQUOTE(JSON_EXTRACT(nutrients, '$.calories'))
                AS DECIMAL(10,2)
            ) {operator} %s
        """
        values.append(value)

    cursor.execute(query, values)
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(results)

    return jsonify(data)
if __name__ =="__main__":
    app.run(debug=True)







