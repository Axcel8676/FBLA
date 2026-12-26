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
#
# TO DO: set a way to see like an schedule
import getpass
import os
from databases import dbFunctions
from msj import commands

#Will make sure the admin sig in
def sigIn()->list:#retuns a list :true/false, name
    sigin = [False,""]
    info = []#temp, will store the user data
    comand = input("Comand: ")

    if(comand.lower() == "s"):#Sigin
        userName = input("User: ")
        password = getpass.getpass("Password: ")
        info = dbFunctions.getInfo("admin",userName,"name")

        if info[0][1]==userName and info[0][2]==password:
            sigin[1] = info[0][1]
            sigin[0] = True

    elif(comand.lower()== "c"):#Create
        userName = input("Please enter a Username for the account: ")
        # needs to verify that User hasn't been selected
        password = getpass.getpass("Please enter the password: ")
        dbFunctions.add("admin",userName,password)

        info = dbFunctions.getInfo("admin",userName,"name")
        sigin[1] = info[0][1]
        sigin[0] = True

    return sigin

dbFunctions.start()
sigin = False
open = True

while(open):
    #prints the commands
    print(commands.initialOp)

    sig = sigIn()#to verify the admin has a account

    if sig[0]:#if they log in succesfully
        name = sig[1]

        while(open):
            os.system('clear')#cleanss the terminal
            print(commands.home)

            holder = input(f"{name} Command: ")
            holder = holder.lower()

            if holder=="m":#manage
                os.system('clear')#cleans the terminal

                while(True):
                    print(commands.volunterOp)
                    holder = input(f"{name} Command: ")
                    holder = holder.lower()

                    if holder == "d":
                        pass

                    elif holder =="a":
                        pass

                    elif holder =="h":#go back home
                        break

            elif holder=="q":#quit
                open = False

    else:
        print("Error please try again")
