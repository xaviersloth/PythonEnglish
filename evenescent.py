import os
from datetime import datetime
from zoneinfo import ZoneInfo

myo = True # This declares what mode the processing is in

def CalculateDiv():
    global AmountLessons
    local_tz = ZoneInfo("Australia/Melbourne") 
    today = datetime.now(local_tz)
    target_date = datetime(today.year, 10, 5)
    target_date = target_date.replace(tzinfo=local_tz)
    delta_days = (today - target_date).days
    precise_weeks = delta_days / 7
    AmountLessons = round(precise_weeks) * 4 - 13

def CalculateData():
    kyomi3 = 0
    kyomi4 = 0
    for i in range(len(Data)):
        kyomi3 = kyomi3 + int(Data[kyomi4])
        kyomi4 += 1
    kyomi4 = 0
    #kyomi3 is the number to divide by
    CalculateDiv()
    for i in range(len(Data)):
        if myo:
            kyomi5 = round(int(Data[kyomi4]) / AmountLessons * 100)
        else:
            kyomi5 = round(int(Data[kyomi4]) / kyomi3 * 100)
        if kyomi5 > 0:
           print(str(kyomi5) + "%: " + str(Events[kyomi4]))
        kyomi4 += 1
    input("Press enter to go back! ")
    mainInterface()

def KYOMI2DIES():
     os.system('cls' if os.name == 'nt' else 'clear')

def RenderList(List,Num):
    shirazi = 0
    for i in range(len(List)):
        if Num == 0:
            print(List[shirazi])
        elif Num == 1:
             print(str(shirazi + 1) + " - " + List[shirazi])
        else:
             print("num error!")
        shirazi += 1

def InputData():
    LoadFile()
    RenderList(Events,1)
    while True:
        try:
            myo = int(input("Insert Event: ")) + 1
            if myo < 0 or myo > len(Events) + 1:
                 print("Invalid Input!")
                 continue
            break
        except ValueError:
             print("Invalid Input!")
    
    while True:
        print("Selected: " + Events[myo - 2])
        ampron = input("Are you sure? [Y] or [N]: ")
        if ampron.isalpha():
             if "y" or "n" in ampron:
                  break
             else:
                  continue
        else:   
            print("Invalid Input!")
            continue

    if "y" in ampron:
        kyomi = myo - 2
        Data[kyomi] = str(int(Data[kyomi]) + 1)

        with open('Data.txt', "w") as file:
            pass

        with open('Data.txt', "a") as file:
            for item in Data:
                file.write(f"{item}\n")
        mainInterface()
    else:
        mainInterface()

def LoadFile():
    global Data
    global Events
    with open('Data.txt', 'r') as f:
        Data = f.read().splitlines()
    with open('Events.txt', 'r') as f:
        Events = f.read().splitlines()

def mainInterface():
    KYOMI2DIES()
    print("[1] to display data")
    print("[2] to input data")
    print("[3] to show events")
    print("[4] to reset list")
    print("[5] to exit")
    while True:
        try:
            var = int(input("Input: "))
            if var < 0 or var > 5:
                    print("Invalid Input!")
                    continue
            break
        except ValueError:
               print("Invalid Input!")
    if var == 1:
        KYOMI2DIES()
        LoadFile()
        CalculateData()
    elif var == 2:
         KYOMI2DIES()
         InputData()
    elif var == 3:
         KYOMI2DIES()
         LoadFile()
         RenderList(Events,1)
         input("Press enter to go back! ")
         mainInterface()
    elif var == 4:
        KYOMI2DIES()
        print("smth reset list")
    elif var == 5:
         print("add exit here")
    else:
         print("var from input is out of range")

mainInterface()


