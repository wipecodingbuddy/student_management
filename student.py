print("-------------STUDENT MANAGEMENT SYSTEM-------------")
import csv
import os
while True:
    print("\n 1. ADD STUDENT")
    print("2. VIEW ALL STUDENT")
    print("3. SEARCH STUDENT")
    print("4. UPDATE STUDENT")
    print("5. DELETE STUDENT")
    print("6. COUNT STUDENT")
    print("7. EXIT")

    press = int(input("enter what you want to do : "))

    if press == 1:
        rollno = int(input("enter the roll no : "))
        # name = input("enter the roll no : ")
        f = open("newstudents.csv","r")
        r = csv.reader(f)
        for i in r:
            if i[0] == str(rollno):
                print("------student already exists-----")
                f.close()
                break
        else:
            name = input("enter the roll no : ")
            f = open("newstudents.csv","a+",newline="")
            a = csv.writer(f)
            if f.tell() == 0:   
                a.writerow(["ROLL NO" , "NAME"])
            a.writerow([rollno , name])
            f.close()

    elif press == 2:
        f = open("newstudents.csv","r")
        r = csv.reader(f)
        for i in r:
            print(i)
        f.close()

    elif press == 3:
        rollno = int(input("enter the roll no : "))
        f = open("newstudents.csv","r")
        r = csv.reader(f)

        for i in r:
            if i[0] == "ROLL NO":
                continue                   #SKIPPING THE HEADING

            if i[0] == str(rollno):
                print("----STUDNET FOUND----")
                print("ROLL NO ",i[0])
                print("NAME ",i[1])
                break
        else:
            print("STUDENT NOT FOUND...")
        f.close()

    elif press == 4:
        rollno = int(input("enter the roll no : "))
        f = open("newstudents.csv","r")
        r = csv.reader(f)
        data = list(r)
        f.close()

        for i in data:
            if i[0] == str(rollno):
                newroll = int(input("enter the new roll no : "))
                newname = input("enter the new name  : ")
                i[0] = str(newroll)
                i[1] = newname
                break

        else:
            print("STUDENT NO FOUND")

        f = open("newstudents.csv","w",newline="")
        w = csv.writer(f)
        for i in data:
            w.writerow(i)
        f.close()
        print("STUDENT UPDATED...")


    elif press == 5:
        rollno = int(input("enter the roll no : "))
        f = open("newstudents.csv","r")
        r = csv.reader(f)
        data = list(r)
        f.close()
        count = 0
        f = open("newstudents.csv","w",newline="")
        w = csv.writer(f)
        for i in data:
            if i[0] == str(rollno):
                print("----STUDENT DELETED----")
                count+=1
                continue
            w.writerow(i)

        if count == 0:
            print("----STUDENT NOT FOUND----")
        f.close()

        f = open("newstudents.csv","r")
        r = csv.reader(f)
        print("UPDATED STUDENT DATA")
        for i in r:
            print(i)
        f.close()


    elif press == 6:
        count = 0
        f = open("newstudents.csv","r")
        r = csv.reader(f)
        next(r) #SKIPS THE 1ST ROW
        for i in r:
            count+=1
        print("-----NO OF STUDENTS---- : ",count)
        f.close()


    elif press == 7:
        print("-------------------THANKS----------------")
        break

    else:
        print("INVALID OPERATION....")
        break