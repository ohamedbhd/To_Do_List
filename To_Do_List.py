tasks = []

print ("WELCOME TO THE TO-DO LIST APP!")
# 
while True:
    print ("====================")
    print ("1- ADD TASK")
    print ("2- VIEN TASK")
    print ("3- DELETE TASK")
    print ("4- Exit")
    print ("====================")
    
    task=int(input("ENTER TOUR CHOICE [ 1 - 4 ]: "))
    
    if task == 1:
        value = input("ENTER THE TASK: ")
        tasks.append(value)
        print ("TASK ADDED")
    elif task == 2:
        if not tasks:
            print ("====================")
            print ("NO TASKS YET")
        else:
            print ("====================")
            i = 1
            for date in tasks:
                print (i,"-", date)
                i+=1
    elif task == 3:
        if not tasks:
            print ("====================")
            print ("NO TASKS TO DELETE")
        else:
            print ("====================")
            i = 1
            for date in tasks:
                print (i,"-", date)
                i+=1
                print ("====================")
            task_num = int(input ("ENTER TASK TO DELETE: "))
            print ("====================")
            if task_num >= 1 and task_num <= len(tasks):
                deleted = tasks.pop(task_num - 1)
                print (f"DELETED TASK: {deleted}")
            else:
                print ("INVALID VALUE")
                           
    elif task == 4:
        print ("====================")
        print ("GOODBYE!")
        print ("====================")
        break
    else:
        print ("====================")
        print ("INVAILD CHOICE")