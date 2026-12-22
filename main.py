#Serving the Community: Nonprofit Volunteer Management
# Nonprofit organizations rely on volunteers to support programs, events, and community initiatives.
# Effectively managing volunteer information, service opportunities, schedules, and participation can
# help organizations operate more efficiently and increase their impact.

# Use your programming skills to develop a program that helps nonprofit organizations recruit, organize,
# and manage volunteers and community service activities. Your program may be a command-line
# application, desktop application, or interactive interface. Choose the platform that best demonstrates
# your programming skills.
# Your solution should help nonprofit organizations coordinate volunteers, manage service
# opportunities, maintain records, and monitor participation while supporting the needs of both
# volunteers and organization leaders

# task 1: set up data base in which is going to be store the users to sign in(the admins)
# done^

# task 2: set up the command line application in which the firts thing is to ask for sign in or create account
#done^


# task 3: set up a menu in which they could interact more friendly depending on what they want to do
from databases import dbFunctions
from msj import commands

dbFunctions.start()
sigin = False
#Will make sure the admin sig in
def sigIn()->list:#retuns a list :true/false, name
    sigin = [False,""]
    info = []#temp, will store the user data
    comand = input("Comand: ")

    if(comand.lower() == "s"):#Sigin
        userName = input("User: ")
        password = input("Password: ")
        info = dbFunctions.getInfo("admin",userName,"name")
        print(info)
        if info[0][1]==userName and info[0][2]==password:
            sigin[1] = info[0][1]
            sigin[0] = True

    elif(comand.lower()== "c"):#Create
        userName = input("Please enter a Username for the account: ")
        # needs to verify that User hasn't been selected
        password = input("Please enter the password: ")
        dbFunctions.add("admin",userName,password)

        info = dbFunctions.getInfo("admin",userName,"name")
        sigin[1] = info[0][1]
        sigin[0] = True

    return sigin


while(True):
    #prints the commands
    print(commands.initialOp)
    #to verify the admin has a account
    sig = sigIn()
    if sig[0]:#if they log in succesfully
        name = sig[1]

        while(True):
            print(f"Welcome {name}")
            holder = input("Command: ")
    else:
        print("Error please try again")
