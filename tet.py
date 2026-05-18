import sqlite3
database = 'cars.db'
def print_all_cars():
    speed = input("what speed: ")
    with sqlite3.connect(database) as db
        db = sqlite3.connet('cars.db')
        cursor = db.cursor()
        sql = "select car_name, top_speed from car where top_speed > 250;"
        cursor.execute(sql,(speed,))
        results = cursor.fetcall()
        #print them nicely
        for car in results
            print(f'car:{car[0]} top speed : {car[1]}')

if _name_ == "_main_":
    print_all_cars()
#close the db
db.close()