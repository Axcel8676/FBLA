# will set up the table for the admins accoutns in which
# will cointain the  id, username and password
#TO DO : change table for correct way to store passwords

import sqlite3 # to create the db


# this method may only be call by the package
def verify(database:str)->str:
    result = ""

    if database.lower() == "admin":
        result = "databases/admin.db"

    elif database.lower() =="users":
        result = "databases/users.db"

    else:
        print("Couldn't find database")

    return result

def start():#Must call at the begin
    "will start the databases if not exist"
    # to connect us with the data base
    with sqlite3.connect("databases/admin.db") as con:# will cointain the admins accounts
        cursor = con.cursor()
        # Will create a table containing the id, username and password
        cursor.execute(
            """
            CREATE TABLE if not exists adminUsers
            (id INTEGER PRIMARY KEY, userName TEXT, password TEXT)
            """
            )
    # Will create the users data base
    with sqlite3.connect("databases/users.db") as con:
        cursor = con.cursor()
        cursor.execute(
            """
            CREATE TABLE if not exists users
            (id INTEGER primary key, userName TEXT,password TEXT,admin TEXT)
            """
        )
    # Will create a db to store history of users
    with sqlite3.connect("databases/history.db") as con:
        cursor = con.cursor()
        cursor.execute(
            """
            CREATE TABLE if not exist history
            (id INTEGER primary key,date DEFAULT (datetime('now')),
            name TEXT, user_id INTEGER , action TEXT, admin TEXT),
            FOREIGN KEY(user_id) REFERENCES users(id)
            """
        )
#they only need to write admin or users
def add(database:str,*keys):
    "will add an user to the given database"
    addres = verify(database)

    fullkeys =(None,) +keys
    if addres :
        temp = "(?,"
        for i in range(len(keys)):
            if i == len(keys)-1:#meaning we are on the last element
                temp+="?)"
            else:
                temp+="?,"

        with sqlite3.connect(addres) as con:
            cursor = con.cursor()
            if database.lower() == "admin":
                cursor.execute(
                    f"insert into adminUsers values{temp}",
                    fullkeys,
                )
            else:
                cursor.execute(
                    f"insert into users values{temp}",
                    fullkeys,
                )
        # the reason whe put the values after is to prevent
        # a sql injection that is a way that people use to
        # stole your data

#needs db and a tuple that contains strings
def display(database:str,*keys:str):
    """
    Will give the data from the given databse,
    it accepts the arguments that want to be
    display like id, name
    """
    addres =  verify(database)
    if addres:
        with sqlite3.connect(addres) as con:
            cursor = con.cursor()
            if database.lower() == "admin":
                cursor.execute(f"SELECT {keys} from adminUsers")
            else:
                cursor.execute(f"SELECT {keys} from users")
            temp = cursor.fetchall()#will return all the data that has that specifications
            for i in range(len(keys)):
                for a in temp:
                    #will print each requested data
                    print(keys[i]+": ",a[i])#may return an error


def getInfo(database:str, key,type:str)->list:
    "will return all the information from the id or name from the db"
    addres =  verify(database)
    temp= []

    if addres:
        with sqlite3.connect(addres) as con:
            cursor = con.cursor()

            if database.lower() == "admin":
                if type.lower() == "id":
                    cursor.execute("SELECT * from adminUsers Where id = ?", (key,))

                if type.lower() == "name":
                    cursor.execute("SELECT * from adminUsers Where userName = ?", (key,))
            else:
                if type.lower() == "id":
                    cursor.execute("SELECT * from users Where id = ?", (key,))

                if type.lower() == "name":
                    cursor.execute("SELECT * from users Where userName = ?", (key,))

            temp = cursor.fetchall()#will return all the data that has that specifications

    return temp


def delete(database:str,userid:int):
    "Will delete a user from the given database"

    pass
