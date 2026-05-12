# Using Flask to build the rest server
# Author: Andre Hoarau
# Imports for the flask server


from flask import Flask, request, jsonify, abort
import mysql.connector
import dbconfig

app = Flask(__name__)


@app.route('/')
def index():
    return "This is the main page"


#  GET all fish
@app.route('/fish', methods=['GET'])
def get_fish():
    db = mysql.connector.connect(**dbconfig.mysql)
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            fishId,
            species,
            sizecm,
            weight,
            location_name,
            ST_X(location_coords) AS latitude,
            ST_Y(location_coords) AS longitude,
            lure,
            picture_link
        FROM andre_fish_log
    """)

    results = cursor.fetchall()

    cursor.close()
    db.close()

    return jsonify(results)


# GET fish by ID
@app.route('/fish/<int:id>', methods=['GET'])
def get_fish_by_id(id):
    db = mysql.connector.connect(**dbconfig.mysql)
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            fishId,
            species,
            sizecm,
            weight,
            location_name,
            ST_X(location_coords) AS latitude,
            ST_Y(location_coords) AS longitude,
            lure,
            picture_link
        FROM andre_fish_log
        WHERE fishId = %s
    """, (id,))

    result = cursor.fetchone()

    cursor.close()
    db.close()

    if result is None:
        return jsonify({"error": "Fish not found"}), 404

    return jsonify(result)


#  POST (add a new fish)
@app.route('/fish', methods=['POST'])
def add_fish():
    data = request.json

    db = mysql.connector.connect(**dbconfig.mysql)
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO andre_fish_log 
        (species, sizecm, weight, location_name, location_coords, lure, picture_link)
        VALUES (%s, %s, %s, %s, ST_GeomFromText(%s, 4326), %s, %s)
    """, (
        data.get('species'),
        data.get('sizecm'),
        data.get('weight'),
        data.get('location_name'),
        f"POINT({data.get('latitude')} {data.get('longitude')})",
        data.get('lure'),
        data.get('picture_link')
    ))

    db.commit()

    cursor.close()
    db.close()

    return jsonify({"message": "Fish added successfully"}), 201


if __name__ == "__main__":
    app.run(debug=True)