#!/usr/bin/python3
import sqlite3

class DBConnect:
    def __init__(self):
        self._db = sqlite3.connect('information.db')
        self._db.row_factory = sqlite3.Row
        self._db.execute('''
            CREATE TABLE IF NOT EXISTS Comp(
                ID INTEGER PRIMARY KEY AUTOINCREMENT, 
                Name VARCHAR(255), 
                Gender VARCHAR(50), 
                Phone VARCHAR(20),
                Comment TEXT
            )
        ''')
        self._db.commit()

    def Add(self, name, gender, phone, comment):
        self._db.execute('INSERT INTO Comp (Name, Gender, Phone, Comment) VALUES (?,?,?,?)',(name,gender,phone,comment))
        self._db.commit()
        return 'Your complaint has been submitted.'

    def ListRequest(self):
        cursor = self._db.execute('SELECT * FROM Comp')
        return cursor

    def Delete(self, comp_id):
        self._db.execute('DELETE FROM Comp WHERE ID=?', (comp_id,))
        self._db.commit()

    def Update(self, comp_id, name, gender, phone, comment):
        self._db.execute('UPDATE Comp SET Name=?, Gender=?, Phone=?, Comment=? WHERE ID=?',
                         (name, gender, phone, comment, comp_id))
        self._db.commit()
