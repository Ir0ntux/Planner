import sqlite3

try:
    sqliteConnection = sqlite3.connect('planner.db')
    cursor = sqliteConnection.cursor()
    print('DB Init')

    query = 'SELECT sqlite_version();'
    cursor.execute(query)

    result = cursor.fetchall()
    print(f'SQLite Version is {result}')


    cursor.close()

except sqlite3.Error as error:
    print('Error occurred -', error)

finally:
    if sqliteConnection:
        sqliteConnection.close()
        print('SQLite Connection closed')
