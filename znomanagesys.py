import mysql.connector as aa
from prettytable import PrettyTable
from datetime import date, timedelta, datetime
global pk
global ps
global pv
mm=aa.connect(host="localhost",user="root",passwd="root",database="znomanagesys")
cc=mm.cursor()
def table():
    columns = [i[0] for i in cc.description]
    table = PrettyTable(columns)
    for row in cc.fetchall():
        table.add_row(row)
    print(table)
def tocheckdate():
    while True:
        dat=input("enter the date(eg.2024-01-15):")
        n=1
        rr=0
        if len(dat)<10:
            rr+=1
        for k in dat:
            if n==1:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==2:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==3:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==4:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==5:
                if k=='-':
                    rr=rr
                else:
                    rr+=1
            elif n==6:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==7:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==8:
                if k=='-':
                    rr=rr
                else:
                    rr+=1
            elif n==9:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            elif n==10:
                if((k).isdigit()):
                    rr=rr
                else:
                    rr+=1
            n+=1
        if rr==0:
            return dat
            break
        else:
            print("  enter the date in correct order")
            continue
def daycheck():
    cc.execute("select dayname(curdate())")
    for i in cc.fetchone():
        return(i)
def signin(a):#signin verification
    global pn
    while True:
        id=input("id      :")
        cc.execute("select id from password where person='md'")
        p=cc.fetchone()
        cc.execute("select id from password where person='staff'")
        pp=cc.fetchone()
        for i in p:
            for j in pp:
                if id==i:
                    password=input("password:")
                    cc.execute("select password from password where person='md'")
                    pc=cc.fetchone()
                    for k in pc:
                        if password==k:
                            pn='md'    
                        else:
                            pn='invalid'
                            print("     invalid password")
                elif id==j:
                    password=input("password:")
                    cc.execute("select password from password where person='staff'")
                    pc=cc.fetchone()
                    for k in pc:
                        if password==k:
                            pn='staff'
                        else:
                            pn="invalid"
                            print("   invalid password")
                else:
                    pn="invalid"
                    print("    invalid ID")
        if pn=="invalid":
            continue
        elif pn=="md" or "staff":  
            return pn
            break
def allstuattendance(dat):
    cc.execute("select count(attendance) from attendance where dat='{}'".format(dat))
    for i in cc.fetchone():
        if i!=0:
            global pv
            pv="given" #otherwise print yesterdays progress
            cc.execute("select count(attendance) from attendance where dat='{}' and course='cm'".format(dat))
            for i in cc.fetchone():
                if i!=0:
                    print("")
                    print("CODE MONKEY:")
                    print("")
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and extra='no'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            cc.execute("select admno,name,attendance from attendance where dat='{}' and extra='no' and course='cm' order by name".format(dat))
                            table()
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and extra='yes'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("extra day student:")
                            print("")
                            cc.execute("select admno,name,attendance from attendance where dat='{}' and extra='yes' and course='cm' order by name".format(dat))
                            table()
                else:
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and attendance='p'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("code monkey attendance not given on",dat)  
                            print("")
                        else:
                            print("")
                            print("code monkey students not come on",dat)  
                            print("")
            cc.execute("select count(attendance) from attendance where dat='{}' and course='py'".format(dat))
            for i in cc.fetchone():
                if i!=0:
                    print("")
                    print("")
                    print("PYTHON:")
                    print("")
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and extra='no'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            cc.execute("select admno,name,attendance from attendance where dat='{}' and extra='no' and course='py' order by name".format(dat))
                            table()
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and extra='yes'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("extra day student:")
                            print("")
                            cc.execute("select admno,name,attendance from attendance where dat='{}' and extra='yes' and course='py' order by name".format(dat))
                            table()
                else:
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='py'  and attendance='p'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("PYTHON progress not given on",dat)  
                            print("")
                        else:
                            print("")
                            print("PYTHON students not come on",dat)  
                            print("")
            cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and attendance ='p' and extra='no'".format(dat))
            for i in cc.fetchone():
                cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and attendance ='a' and extra='no'".format(dat))
                for j in cc.fetchone():
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and extra='yes'".format(dat))
                    for k in cc.fetchone():
                        print("")    
                        print("no of codemonkey students present:",i)
                        print("no of codemonkey students absent :",j)
                        print(" no of codemonkey extra students :",k)
            cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and attendance ='p' and extra='no'".format(dat))
            for i in cc.fetchone():
                cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and attendance ='a' and extra='no'".format(dat))
                for j in cc.fetchone():
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and extra='yes'".format(dat))
                    for k in cc.fetchone():
                        print("")    
                        print("no of python students present:",i)
                        print("no of python students absent :",j)
                        print(" no of python extra students :",k)
        else:    
            pv="not given"
            print("")
            print("  attendance was not given at",dat)
            print("")
def overallstuprogress(dat):
    cc.execute("select count(progress) from progress where dat='{}'".format(dat))
    for i in cc.fetchone():
        if i!=0:
            global pv
            pv="given" #otherwise print yesterdays progress
            cc.execute("select count(progress) from progress where dat='{}' and course='cm'".format(dat))
            for i in cc.fetchone():
                if i!=0:
                    print("")
                    print("CODE MONKEY:")
                    print("")
                    cc.execute("select count(progress) from progress where dat='{}' and course='cm' and extra='no'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            cc.execute("select admno,name,progress from progress where dat='{}' and extra='no' and course='cm' order by name".format(dat))
                            table()
                    cc.execute("select count(progress) from progress where dat='{}' and course='cm' and extra='yes'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("extra day student:")
                            print("")
                            cc.execute("select admno,name,progress from progress where dat='{}' and extra='yes' and course='cm' order by name".format(dat))
                            table()
                else:
                    cc.execute("select count(attendance) from attendance where dat='{} and course='cm' and attendance='p'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("code monkey progress not given on",dat)  
                            print("")
                        else:
                            print("")
                            print("code monkey students not come on",dat)  
                            print("")
            cc.execute("select count(progress) from progress where dat='{}' and course='py'".format(dat))
            for i in cc.fetchone():
                if i!=0:
                    print("")
                    print("PYTHON:")
                    print("")
                    cc.execute("select count(progress) from progress where dat='{}' and course='py' and extra='no'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            cc.execute("select admno,name,progress from progress where dat='{}' and extra='no' and course='py' order by name".format(dat))
                            table()
                    cc.execute("select count(progress) from progress where dat='{}' and course='py' and extra='yes'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("extra day student:")
                            print("")
                            cc.execute("select admno,name,progress from progress where dat='{}' and extra='yes' and course='py' order by name".format(dat))
                            table()
                else:
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='py'  and attendance='p'".format(dat))
                    for i in cc.fetchone():
                        if i!=0:
                            print("")
                            print("PYTHON progress not given on",dat)  
                            print("")
                        else:
                            print("")
                            print("PYTHON students not come on",dat)  
                            print("")
            cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and attendance ='p' and extra='no'".format(dat))
            for i in cc.fetchone():
                cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and attendance ='a' and extra='no'".format(dat))
                for j in cc.fetchone():
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='cm' and extra='yes'".format(dat))
                    for k in cc.fetchone():
                        print("")    
                        print("no of codemonkey students present:",i)
                        print("no of codemonkey students absent :",j)
                        print(" no of codemonkey extra students :",k)
            cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and attendance ='p' and extra='no'".format(dat))
            for i in cc.fetchone():
                cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and attendance ='a' and extra='no'".format(dat))
                for j in cc.fetchone():
                    cc.execute("select count(attendance) from attendance where dat='{}' and course='py' and extra='yes'".format(dat))
                    for k in cc.fetchone():
                        print("")    
                        print("no of python students present:",i)
                        print("no of python students absent :",j)
                        print(" no of python extra students :",k)
        else:
            pv="not given"
            print("")
            print("  progress was not given at",dat)
            print("")
def allstudetail(a):#student details to see
    while True:
        cc.execute("select onoff from settings where sett='daily progress'")
        p=cc.fetchone()
        for i in p:
            if i=="on":
                print("")
                print("     OPTIONS")
                print("a) progress")
                print("b) attendance")
                print("c) fees detail")
                print("d) studying students")
                print("e) finished students")
                print("f) move to main menu")
                print("G) EXIT")
            else:#if progress is off
                print("")
                print("     OPTIONS")
                print("A) attendance")
                print("B) fees detail")
                print("C) studying students")
                print("D) finished students")
                print("E) move to main menu")
                print("F) EXIT")
            nut=input("enter the OPTION you need(eg.a):")
            if i=="on":
                if nut=="a" or nut=="A":
                    nut='progress'
                elif nut=="b" or nut=="B":
                    nut='attendance'
                elif nut=="c" or nut=="C":
                    nut='fees detail'
                elif nut=="d" or nut=="D":
                    nut='studying students'
                elif nut=="e" or nut=="E":
                    nut='finished students'
                elif nut=="f" or nut=="F":
                    nut='move to main menu'
                elif nut=="g" or nut=="G":
                    nut='EXIT'
                else:
                    ps='nobreak'
                    pk="nobreak"
                    print("WRONG OPTION enter the correct option")
                    continue
            else:
                if nut=="a" or nut=="A":
                    nut='attendance'
                elif nut=="b" or nut=="B":
                    nut='fees detail'
                elif nut=="c" or nut=="C":
                    nut='studying students'
                elif nut=="d" or nut=="D":
                    nut='finished students'
                elif nut=="e" or nut=="E":
                    nut='move to main menu'
                elif nut=="f" or nut=="F":
                    nut='EXIT'
                else:
                    ps='nobreak'
                    pk="nobreak"
                    print("WRONG OPTION enter the correct option")
                    continue

            if nut=='progress':
                print("")
                print("             TODAYS PROGRESS")
                overallstuprogress(date.today())
                if pv=="not given":
                    print("")
                    print("             YESTERDAYS PROGRESS")
                    overallstuprogress(date.today()- timedelta(days=1))
                while True:
                    print("")
                    print("     OPTIONS")
                    print("1) see other days progress")
                    print("2) move to see overall detail")
                    print("3) move to main menu")
                    print("4) exit")
                    nn=input("enter your choice(eg.1):")
                    if nn=='1':
                        dat=tocheckdate()
                        print("")
                        print(' ',dat,"PROGRESS:")
                        overallstuprogress(dat)
                    elif nn=='2':
                        pk="no break"
                        ps='nobreak'
                        break
                    elif nn=='3':
                        ps='nobreak'
                        pk="break"
                        break
                    elif nn=='4':
                        ps='break'
                        pk="break"
                        break
                    else:
                        pk="nobreak"
                        ps='nobreak'
                        print("WRONG OPTION enter the correct option")
                        continue
            elif nut=='attendance':
                print("")
                print("TODAYS attendance:")
                allstuattendance(date.today())
                if pv=="not given":
                    print("yesterday attendance:")
                    allstuattendance(date.today()- timedelta(days=1))
                while True:
                    print("")
                    print("     OPTIONS")
                    print("1) see other days attendance")
                    print("2) move to see overall detail")
                    print("3) move to main menu")
                    print("4) exit")
                    nn=input("enter your choice(eg.1):")
                    if nn=='1':
                        dat=tocheckdate()
                        print(dat,"attendance:")
                        allstuattendance(dat)
                    elif nn=='2':
                        pk="no break"
                        break
                    elif nn=='3':
                        ps='nobreak'
                        pk="break"
                        break
                    elif nn=='4':
                            
                        ps='break'
                        pk="break"
                        break
                    else:
                        print("WRONG OPTION enter the correct option")
                        continue
            elif nut=='fees detail':
                print("")
                print("         FEES PENDING STUDENTS")
                print("")
                cc.execute("select count(notgivenmonth) from studdetail where notgivenmonth >0")
                for i in cc.fetchone():
                    if i!=0:
                        cc.execute("select count(notgivenmonth) from studdetail where course='codemonkey' and notgivenmonth >0")
                        for i in cc.fetchone():
                            if i!=0:
                                print(" CODE MONKEY:")
                                print("")
                                cc.execute("select admno,name,notgivenmonth as 'MONTH PENDING' from studdetail where course='codemonkey' order by name")
                                table()
                        cc.execute("select count(notgivenmonth) from studdetail where course='python' and notgivenmonth >0")
                        for i in cc.fetchone():
                            if i!=0:
                                print(" python:")
                                print("")
                                cc.execute("select admno,name,notgivenmonth as 'MONTH PENDING' from studdetail where course='python' order by name")
                                table()
                        cc.execute("select count(notgivenmonth) from studdetail where course='codemonkey' and notgivenmonth >0")
                        for i in cc.fetchone():
                            print("no of code monkey students not paid fees:",i)
                        cc.execute("select count(notgivenmonth) from studdetail where course='python' and notgivenmonth >0")
                        for i in cc.fetchone():
                            print("no of python students not paid fees:",i)   
                    else:
                        print(" ALL THE STUDENTS HAVE PAID COST")
                print("")
                print("     CURRENT MONTH FEES PAID STUDENTS")
                print("")
                cc.execute("select count(dat) from fees where month(dat)=month(curdate()) and year(dat)=year(curdate())")
                for i in cc.fetchone():
                    if i!=0:
                        cc.execute("select count(dat) from fees where month(dat)=month(curdate()) and course='cm' and year(dat)=year(curdate())")
                        for i in cc.fetchone():
                            if i!=0:
                                print(" CODE MONKEY:")
                                print("")
                                cc.execute("select admno,name,costgiven from fees where month(dat)=month(curdate()) and year(dat)=year(curdate()) and course='cm' order by name")
                                table()
                        cc.execute("select count(dat) from fees where month(dat)=month(curdate()) and year(dat)=year(curdate()) and course='py'")
                        for i in cc.fetchone():
                            if i!=0:
                                print(" python:")
                                print("")
                                cc.execute("select admno,name,costgiven from fees where month(dat)=month(curdate()) and year(dat)=year(curdate()) and course='py' order by name")
                                table()
                        print("")
                        cc.execute("select sum(costgiven) from fees where month(dat)=month(curdate()) and year(dat)=year(curdate()) and course='cm'")
                        for i in cc.fetchone():
                            print("cost paid by code monkey students :",i)
                        cc.execute("select sum(costgiven) from fees where month(dat)=month(curdate()) and year(dat)=year(curdate()) and course='py'")
                        for i in cc.fetchone():
                            print("cost paid by python students      :",i)
                            print("                                  --------")
                        cc.execute("select sum(costgiven) from fees where month(dat)=month(curdate()) and year(dat)=year(curdate())")
                        for i in cc.fetchone():
                            print("                                  ",i)
                            print("                                  --------")
                    else:
                        print("NO STUDENTS HAVE PAID COST ON THIS MONTH")
                while True:
                    print("")
                    print("     OPTIONS")
                    print("1) see other MONTH FEES DETAIL")
                    print("2) move to see overall detail")
                    print("3) move to main menu")
                    print("4) exit")
                    nn=input("enter your choice(eg.1):")
                    if nn=='1':
                        while True:
                            ass=int(input("enter month number:"))
                            if ass>12:
                                print(" enter the month number correctly") 
                            else:
                                break
                        while True:
                            ask=int(input("enter year :"))
                            nooo=datetime.now()
                            year=nooo.year
                            if ask<2023 or ask>year:
                                print(" enter the year correctly")
                            else:
                                break
                        print("     ",ass,'-',ask,"FEES PAID STUDENTS")
                        print("")
                        cc.execute("select count(dat) from fees where month(dat)='{}' and year(dat)='{}'".format(ass,ask))
                        for i in cc.fetchone():
                            if i!=0:
                                cc.execute("select count(dat) from fees where month(dat)='{}' and course='cm' and year(dat)='{}'".format(ass,ask))
                                for i in cc.fetchone():
                                    if i!=0:
                                        print(" CODE MONKEY:")
                                        print("")
                                        cc.execute("select admno,name,costgiven from fees where month(dat)='{}' and year(dat)='{}' and course='cm' order by name".format(ass,ask))
                                        table()
                                cc.execute("select count(dat) from fees where month(dat)='{}' and year(dat)='{}' and course='py'".format(ass,ask))
                                for i in cc.fetchone():
                                    if i!=0:
                                        print(" python:")
                                        print("")
                                        cc.execute("select admno,name,costgiven from fees where month(dat)='{}' and year(dat)='{}' and course='py' order by name".format(ass,ask))
                                        table()
                                print("")
                                cc.execute("select sum(costgiven) from fees where month(dat)='{}' and year(dat)='{}' and course='cm'".format(ass,ask))
                                for i in cc.fetchone():
                                    print("cost paid by code monkey students :",i)
                                    cc.execute("select sum(costgiven) from fees where month(dat)='{}' and year(dat)='{}' and course='py'".format(ass,ask))
                                for i in cc.fetchone():
                                    print("cost paid by python students      :",i)
                                    print("                                  --------")
                                cc.execute("select sum(costgiven) from fees where month(dat)='{}' and year(dat)='{}'".format(ass,ask))
                                for i in cc.fetchone():
                                    print("                                  ",i)
                                    print("                                  --------")
                            else:
                                print("NO STUDENTS HAVE PAID COST ON",ass,'-',ask, "MONTH")
                    elif nn=='2':
                        pk="no break"
                        break
                    elif nn=='3':
                        ps='nobreak'
                        pk="break"
                        break
                    elif nn=='4':
                        
                        ps='break'
                        pk="break"
                        break
                    else:
                        print("WRONG OPTION enter the correct option")
                        continue
            elif nut=='studying students':
                print("")
                print(date.today().year,"LEARNING STUDENTS:")
                print("")
                cc.execute("select count(admno) from studdetail ")
                for i in cc.fetchone():
                    if i!=0:
                        cc.execute("select count(admno) from studdetail where course='codemonkey'")
                        for i in cc.fetchone():
                            if i!=0:
                                print(" CODE MONKEY:")
                                print("")
                                cc.execute("select progress.admno,progress.name,codemonkeyid.id,codemonkeyid.password,max(progress.progress) as 'last progress',(count(case when attendance.attendance='p' then 1 end)*100)/count(*) as 'attendance%',studdetail.dayscoming as'DAYS COMING', studdetail.phno from progress join attendance on progress.admno=attendance.admno join studdetail on attendance.admno=studdetail.admno join codemonkeyid on studdetail.admno=codemonkeyid.admno where studdetail.course='codemonkey' group by attendance.admno,progress.name")
                                table()
                        cc.execute("select count(admno) from studdetail where course='python'")
                        for i in cc.fetchone():
                            if i!=0:
                                print(" python:")
                                print("")
                                cc.execute("select progress.admno,progress.name,max(progress.progress) AS 'LAST PROGRESS',(count(case when attendance.attendance='p' then 1 end)*100)/count(*) as 'attendance%',studdetail.dayscoming as'DAYS COMING', studdetail.phno from progress join attendance on progress.admno=attendance.admno join studdetail on attendance.admno=studdetail.admno where studdetail.course='python' group by attendance.admno,progress.name")
                                table()
                        cc.execute("select count(admno) from studdetail where course='codemonkey'")
                        for i in cc.fetchone():
                            print("")
                            print("no of students learning code monkey:",i)
                        cc.execute("select count(admno) from studdetail where course='python'")
                        for i in cc.fetchone():
                            print("")
                            print("no of students learning python:",i)
                       
                while True:
                    print("")
                    print("     OPTIONS")
                    print("1) move to see overall detail")
                    print("2) move to main menu")
                    print("3) exit")
                    nn=input("enter your choice(eg.1):")
                    if nn=='1':
                        pk="no break"
                        break
                    elif nn=='2':
                        ps='nobreak'
                        pk="break"
                        break
                    elif nn=='3':
                           
                        ps='break'
                        pk="break"
                        break
                    else:
                        print("WRONG OPTION enter the correct option")
                        continue
                        
            elif nut=='finished students':
                print("")
                cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate())")
                for i in cc.fetchone():
                    if i!=0:
                        print("")
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='codemonkey' and status='finished'")
                        for i in cc.fetchone():
                            if i!=0:
                                print("             CODE MONKEY")
                                print("")
                                print(ask,"FINISHED STUDENTS:")
                                print("")
                                cc.execute("SELECT droppedstudent.admno,droppedstudent.name,codemonkeyid.id,codemonkeyid.password,average as 'average%',droppedstudent.attendance AS 'attendance%',droppedstudent.doa AS admission,droppedstudent.droppedat AS finished,droppedstudent.bendingcost AS 'PENDING COST' FROM droppedstudent JOIN codemonkeyid ON droppedstudent.admno = codemonkeyid.admno WHERE YEAR(droppedat) = year(curdate()) AND droppedstudent.course = 'codemonkey' AND droppedstudent.status = 'finished' ORDER BY droppedstudent.droppedat")
                                table()
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='codemonkey' and status='dropped'")
                        for i in cc.fetchone():
                            if i!=0:
                                print("")
                                print(ask,"DROPPED STUDENTS:")
                                print("")
                                cc.execute("select droppedstudent.admno,droppedstudent.name,codemonkeyid.id,codemonkeyid.password,average as, 'average%'droppedstudent.attendance as 'attendance%',droppedstudent.lastprog  as 'last progress',droppedstudent.reason as 'REASON FOR DROPPING', droppedstudent.doa as admission ,droppedstudent.droppedat as 'dropped date',droppedstudent.bendingcost as 'PENDING COST' from droppedstudent join codemonkeyid on droppedstudent.admno=codemonkeyid.admno where year(droppedat)=year(curdate()) and droppedstudent.course='codemonkey' and droppedstudent.status='dropped' ORDER BY droppedstudent.droppedat")
                                table()
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='python' and status='finished'")
                        for i in cc.fetchone():
                            if i!=0:
                                print("")
                                print(" python:")
                                print("")
                                print(ask,"FINISHED STUDENTS:")
                                print("")
                                cc.execute("select admno,name,average as 'average%',attendance as 'attendance%',doa as admission ,droppedat as finished,bendingcost AS 'PENDING COST' from droppedstudent where year(droppedat)=year(curdate()) and course='python'and status='finished' ORDER BY droppedat")
                                table()
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='python' and status='dropped'")
                        for i in cc.fetchone():
                            if i!=0:
                                print(ask,"DROPPED STUDENTS:")
                                print("")
                                cc.execute("select admno,name,attendance as 'attendance%',lastprog  as lastprogress,reason as REASONFORDROPPING,doa as admission ,droppedat ,bendingcost AS 'PENDING COST' from droppedstudent where year(droppedat)=year(curdate()) and course='codemonkey' and status='dropped' ORDER BY droppedat")
                                table()
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='codemonkey' and status='finished'")
                        for i in cc.fetchone():
                            print("no of students finished code monkey:",i)
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='codemonkey' and status='dropped'")
                        for i in cc.fetchone():
                            print("no of students dropped code monkey:",i)
                            print("")
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='python' and status='finished'")
                        for i in cc.fetchone():
                            print("no of students finished python:",i)
                        cc.execute("select count(admno) from droppedstudent where year(droppedat)=year(curdate()) and course='python' and status='dropped'")
                        for i in cc.fetchone():
                            print("no of students dropped python:",i)
                            print("")
                    else:
                        print("NO STUDENTS HAVE finished THIS YEAR")
                    while True:
                        print("")
                        print("     OPTIONS")
                        print("1) see other YEAR FINISHED STUDENTS DETAIL")
                        print("2) move to see overall detail")
                        print("3) move to main menu")
                        print("4) exit")
                        nn=input("enter your choice(eg.1):")
                        if nn=='1':
                            while True:
                                ask=int(input("enter year :"))
                                nooo=datetime.now()
                                year=nooo.year
                                if ask<2023 or ask>year:
                                    print(" enter the year correctly")
                                else:
                                    break
                            print("")
                            cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}'".format(ask))
                            for i in cc.fetchone():
                                if i!=0:
                                    print("")
                                    print("             CODE MONKEY")
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='codemonkey' and status='finished'".format(ask))
                                    for i in cc.fetchone():
                                        if i!=0:
                                            print("")
                                            print(ask,"FINISHED STUDENTS:")
                                            print("")
                                            cc.execute("SELECT droppedstudent.admno,droppedstudent.name,codemonkeyid.id,codemonkeyid.password,average as 'average%',droppedstudent.attendance AS 'attendance%',droppedstudent.doa AS admission,droppedstudent.droppedat AS finished,droppedstudent.bendingcost AS 'PENDING COST' FROM droppedstudent JOIN codemonkeyid ON droppedstudent.admno = codemonkeyid.admno WHERE YEAR(droppedat) = '{}' AND droppedstudent.course = 'codemonkey' AND droppedstudent.status = 'finished' ORDER BY droppedstudent.droppedat".format(ask))
                                            table()
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='codemonkey' and status='dropped'".format(ask))
                                    for i in cc.fetchone():
                                        print(i)
                                        if i!=0:
                                            print(ask,"DROPPED STUDENTS:")
                                            print("")
                                            cc.execute("select droppedstudent.admno,droppedstudent.name,codemonkeyid.id,codemonkeyid.password,average as 'average%',droppedstudent.attendance as 'attendance%',droppedstudent.lastprog  as 'last progress',droppedstudent.reason as 'REASON FOR DROPPING', droppedstudent.doa as admission ,droppedstudent.droppedat as 'dropped date',droppedstudent.bendingcost as'PENDING COST' from droppedstudent join codemonkeyid on droppedstudent.admno=codemonkeyid.admno where year(droppedat)='{}' and droppedstudent.course='codemonkey' and droppedstudent.status='dropped' ORDER BY droppedstudent.droppedat".format(ask))
                                            table()
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='python' and status='finished'".format(ask))
                                    for i in cc.fetchone():
                                        if i!=0:
                                            print("")
                                            print(" python:")
                                            print("")
                                            print(ask,"FINISHED STUDENTS:")
                                            print("")
                                            cc.execute("select admno,name,average as 'average%',attendance as 'attendance%',doa as admission ,droppedat as finished,bendingcost AS 'PENDING COST' from droppedstudent where year(droppedat)='{}' and course='python'and status='finished' ORDER BY droppedat".format(ask))
                                            table()
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='python' and status='dropped'".format(ask))
                                    for i in cc.fetchone():
                                        if i!=0:
                                            print(ask,"DROPPED STUDENTS:")
                                            print("")
                                            cc.execute("select admno,name,attendance as 'attendance%',lastprog  as lastprogress,reason as REASONFORDROPPING,doa as admission ,droppedat ,bendingcost AS 'PENDING COST' from droppedstudent where year(droppedat)='{}' and course='codemonkey' and status='dropped' ORDER BY droppedat".format(ask))
                                            table()
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='codemonkey' and status='finished'".format(ask))
                                    for i in cc.fetchone():
                                        print("no of students finished code monkey:",i)
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='codemonkey' and status='dropped'".format(ask))
                                    for i in cc.fetchone():
                                        print("no of students dropped code monkey:",i)
                                        print("")
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='python' and status='finished'".format(ask))
                                    for i in cc.fetchone():
                                        print("no of students finished python:",i)
                                    cc.execute("select count(admno) from droppedstudent where year(droppedat)='{}' and course='python' and status='dropped'".format(ask))
                                    for i in cc.fetchone():
                                        print("no of students dropped python:",i)
                                        print("")
                                else:
                                    print("NO STUDENTS HAVE finished ",ask ," YEAR")
                                   
                        elif nn=='2':
                            pk="no break"
                            break
                        elif nn=='3':
                            ps='nobreak'
                            pk="break"
                            break
                        elif nn=='4':
                            ps='break'
                            pk="break"
                            break
                        else:
                            print("WRONG OPTION enter the correct option")
                            continue
            elif nut=='move to main menu':  
                pk="break"
                ps='nobreak'
                break
            elif nut=='EXIT':
                ps='break'
                pk="break"
                break
            else:
                ps='nobreak'
                pk="nobreak"
                print("WRONG OPTION enter the correct option")
                continue #all overstudent detail end
        if pk=="break":
            break
def feedoverallallstudetail():
    print('')
    def checkfees(ammm):
        cc.execute("select notgivenmonth from studdetail where admno={} ".format(ammm))
        for i in cc.fetchone():
            if i==1:
                p = str(datetime.now().date())
                s=int(p[8]+p[9])
                if s<10:
                    print(" report the stundent to pay fees")
            elif i>1:
                print(" report the stundent to pay",i ,"month pending fees")
    def checkprogresstogive():
        cc.execute("select onoff from settings where sett='daily progress'")
        p=cc.fetchone()
        for i in p:
            if i=="on":
                cc.execute("select count(attendance) from attendance where dat=curdate() and attendance='P'")
                for i in cc.fetchone():
                    if i!=0:
                        return("True")
            else:
                return("False")
    def giveattendance(day,date):
        print("       ",date,"ATTENDANCE")
        print("CODEMONKEY STUDENTS")
        cc.execute("SELECT count(admno) FROM studdetail WHERE dayscoming LIKE '%{}%' and course='codemonkey'".format(day))    
        for i in cc.fetchone():
            if i!=0:
                cc.execute(" SELECT s.admno FROM studdetail s LEFT JOIN attendance a ON s.admno = a.admno AND a.dat = '{}'WHERE s.dayscoming LIKE '%{}%' AND s.course = 'codemonkey' AND a.admno IS NULL ORDER BY s.NAME".format(date,day))    
                for i in cc.fetchall():
                    cc.execute("SELECT name FROM studdetail where admno='{}'".format(i[0]))    
                    for j in cc.fetchone():
                        print("")
                        print("admno:",i[0])
                        print("Name:",j)
                        checkfees(i[0])
                        while True:
                            alp=input("attendance(p/a):")
                            if alp=='P' or alp=='p':
                                cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','P','cm','no')".format(i[0],j,date))
                                mm.commit()
                                break
                            elif alp=='a' or alp=='A':
                                cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','A','cm','no')".format(i[0],j,date))
                                mm.commit()
                                break
                            else:
                                print("invalid enter correct option")
                                continue
                print("")
                print("     codemonkey STUDENTS attendance given")            
            else:
                print("")
                print("no codemonkey students has class today")
        print("")
        print("PYTHON STUDENTS")
        cc.execute("SELECT count(admno) FROM studdetail WHERE dayscoming LIKE '%{}%' and course='python'".format(day))    
        for i in cc.fetchone():
            if i!=0:
                cc.execute(" SELECT s.admno FROM studdetail s LEFT JOIN attendance a ON s.admno = a.admno AND a.dat = '{}'WHERE s.dayscoming LIKE '%{}%' AND s.course = 'python' AND a.admno IS NULL ORDER BY s.NAME".format(date,day))    
                for i in cc.fetchall():
                    cc.execute("SELECT name FROM studdetail where admno='{}'".format(i[0]))    
                    for j in cc.fetchone():
                        print("")
                        print("admno:",i[0])
                        print("Name:",j)
                        checkfees(i[0])
                        while True:
                            alp=input("attendance(p/a):")
                            if alp=='P' or alp=='p':
                                cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','P','py','no')".format(i[0],j,date))
                                mm.commit()
                                break
                            elif alp=='a' or alp=='A':
                                cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','A','py','no')".format(i[0],j,date))
                                mm.commit()
                                break
                            else:
                                print("invalid enter correct option")
                                continue
                print("")
                print("    python STUDENTS attendance given")            
            else:
                print("")
                print("    no python students has class today")           
        while True:
            print("")
            pcb=input("need to give extra student attendance(Y/N):")
            if pcb=="y" or pcb=="Y":
                admno=input("ENTER admno(or)name:")
                cc.execute("SELECT count(admno) FROM studdetail WHERE name LIKE '%{}%' or admno like '{}' ".format(admno,admno))
                for i in cc.fetchone():
                    if i>1:
                        admn=int(input("enter admno:"))
                        cc.execute("SELECT count(admno) FROM studdetail WHERE admno like {} ".format(admn))
                        for i in cc.fetchone():
                            if i==1:
                                cc.execute("SELECT name FROM studdetail WHERE admno like {} ".format(admn))
                                for j in cc.fetchone():
                                    cc.execute("SELECT course FROM studdetail WHERE admno like {} ".format(admn))
                                    for k in cc.fetchone():
                                        checkfees(admn)
                                        print("name:",j)
                                        if k=='python':
                                            cow='py'
                                        elif k=='codemonkey':
                                            cow='cm'
                                        cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','P','{}','yes')".format(i,j,date,cow))
                                        mm.commit()
                                        print("attendance given")
                    elif i==1:
                        if admno.isdigit():
                            cc.execute("SELECT name FROM studdetail WHERE admno like '{}' ".format(admno))
                            for k in cc.fetchone():
                                print("name:",k)
                        else:
                            cc.execute("SELECT admno FROM studdetail WHERE name like '%{}%' ".format(admno))
                            for k in cc.fetchone():
                                print("admno:",k)
                        cc.execute("SELECT admno FROM studdetail WHERE admno like '{}' or name like'%{}%' ".format(admno,admno))
                        for i in cc.fetchone():
                            checkfees(i)
                            cc.execute("SELECT name FROM studdetail WHERE admno like '{}' or name like'%{}%' ".format(admno,admno))
                            for j in cc.fetchone():
                                cc.execute("SELECT course FROM studdetail WHERE admno like '{}' or name like'%{}%' ".format(admno,admno))
                                for k in cc.fetchone():
                                    if k=='python':
                                        cow='py'
                                    elif k=='codemonkey':
                                        cow='cm'
                                    cc.execute("SELECT count(admno) FROM attendance WHERE admno like '{}' and dat='{}'".format(admno,date))
                                    for jd in cc.fetchone():
                                        if jd==1:
                                            cc.execute("update attendance set attendance='p' where dat='{}' and admno={}".format(date,admno))
                                            print(" already given")
                                        else:
                                            cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','P','{}','yes')".format(i,j,date,cow))
                                            mm.commit()
                                            print("  attendance given")   
                    else:
                        print("")
                        print("Invalid detail")
            elif pcb=="n" or pcb=="N":
                break
            else:
                print("")
                print("invalid option")
                continue
        allstuattendance(date)
    while True:
        print("     OPTION")
        print("A) give todays Attendance")
        cc.execute("select count(attendance) from attendance where dat=CURDATE()")
        for i in cc.fetchone():
            if i!=0:
                print("B) change todays attendance")
                cc.execute("select count(attendance) from attendance where dat=DATE_SUB(CURDATE(), INTERVAL 1 DAY)")
                for i in cc.fetchone():
                    if i==0:
                        print("C) give yesterday Attendance")
                        aad=4
                        b=checkprogresstogive()
                        if b=="True":
                            print("D) give todays PROGRESS")
                            print("E) move to main menu")
                            print("F) EXIT")
                        else:
                            print("E) move to main menu")
                            print("F) EXIT")
                            
                    else:    
                        b=checkprogresstogive()
                        if b=="True":
                            print("C) give todays PROGRESS")
                            print("D) move to main menu")
                            print("E) EXIT")
                        else:
                            print("C) move to main menu")
                            print("D) EXIT")
            else:
                cc.execute("select count(attendance) from attendance where dat=DATE_SUB(CURDATE(), INTERVAL 1 DAY)")
                for i in cc.fetchone():
                    if i==0:
                        print("B) give yesterday Attendance")
                        aad=4
                        b=checkprogresstogive()
                        if b=="True":
                            print("C) give todays PROGRESS")
                            print("D) move to main menu")
                            print("E) EXIT")
                            
                        else:
                            print("C) move to main menu")
                            print("D) EXIT")
                            
                    else:    
                        b=checkprogresstogive()
                        if b=="True":
                            print("B) give todays PROGRESS")
                            print("C) move to main menu")
                            print("D) EXIT")
                            
                        else:
                            print("B) move to main menu")
                            print("C) EXIT")
        nut=input("enter the OPTION you need(eg.a):")
        if nut=='a' or nut=='A':
            nut="give today attendance"
        cc.execute("select count(attendance) from attendance where dat=CURDATE()")
        for i in cc.fetchone():
            if i!=0:
                if nut=='b' or nut=='B':
                    nut="change todays attendance"
                cc.execute("select count(attendance) from attendance where dat=DATE_SUB(CURDATE(), INTERVAL 1 DAY)")
                for i in cc.fetchone():
                    if i==0:
                        if nut=='c' or nut=='C':
                            nut="give yesterday attendance"
                        b=checkprogresstogive()
                        if b=="True":
                            if nut=='d' or nut=='D':
                                nut="give todays PROGRESS"
                            if nut=='e' or nut=='E':
                                nut="move to main menu"
                            if nut=='f' or nut=='F':
                                nut="EXIT"
                        else:
                            if nut=='d' or nut=='D':
                                nut="move to main menu"
                            if nut=='e' or nut=='E':
                                nut="EXIT"                            
                    else:    
                        b=checkprogresstogive()
                        if b=="True":
                            if nut=='c' or nut=='C':
                                nut="give todays PROGRESS"
                            if nut=='d' or nut=='D':
                                nut="move to main menu"
                            if nut=='E' or nut=='e':
                                nut="EXIT"
                        else:
                            if nut=='c' or nut=='C':
                                nut="move to main menu"
                            if nut=='d' or nut=='D':
                                nut="EXIT"
            else:
                cc.execute("select count(attendance) from attendance where dat=DATE_SUB(CURDATE(), INTERVAL 1 DAY)")
                for i in cc.fetchone():
                    if i==0:
                        if nut=='b' or nut=='B':
                            nut="give yesterday Attendance"
                        b=checkprogresstogive()
                        if b=="True":
                            if nut=='c' or nut=='C':
                                nut="give todays PROGRESS"
                            if nut=='d' or nut=='D':
                                nut="move to main menu"
                            if nut=='e' or nut=='E':
                                nut="EXIT"    
                        else:
                            if nut=='c' or nut=='C':
                                nut="move to main menu"
                            if nut=='d' or nut=='D':
                                nut="EXIT"
                    else:    
                        b=checkprogresstogive()
                        if b=="True":
                            if nut=='b' or nut=='B':
                                nut="give todays PROGRESS"
                            if nut=='c' or nut=='C':
                                nut="move to main menu"
                            if nut=='d' or nut=='D':
                                nut="EXIT"
                        else:
                            if nut=='b' or nut=='B':
                                nut="move to main menu"
                            if nut=='c' or nut=='C':
                                nut="EXIT"
        if nut=="give today attendance":
            day=daycheck()
            date=datetime.now().date()
            giveattendance(day,date)
        elif nut=="change todays attendance":
            while True:
                date=datetime.now().date()
                admno=input("ENTER admno(or)name:")
                cc.execute("SELECT count(admno) FROM studdetail WHERE name LIKE '%{}%' or admno like '{}' ".format(admno,admno))
                for i in cc.fetchone():
                    if i>1:
                        admn=int(input("enter admno:"))
                        cc.execute("SELECT count(admno) FROM studdetail WHERE admno like {} ".format(admn))
                        for i in cc.fetchone():
                            if i==1:
                                cc.execute("SELECT name FROM studdetail WHERE admno like {} ".format(admn))
                                for j in cc.fetchone():
                                    cc.execute("SELECT course FROM studdetail WHERE admno like {} ".format(admn))
                                    for k in cc.fetchone():
                                        checkfees(admn)
                                        print("name:",j)
                                        if k=='python':
                                            cow='py'
                                        elif k=='codemonkey':
                                            cow='cm'
                                        while True:
                                            alp=input("attendance(p/a):")
                                            if alp=='P' or alp=='p':
                                                cc.execute("SELECT count(admno) FROM attendance WHERE admno like '{}' and dat='{}'".format(admn,date))
                                                for j in cc.fetchone():
                                                    if j==1:
                                                        cc.execute("update attendance set attendance='p' where dat='{}' and admno={}".format(date,admn))
                                                        print(" attendance given")
                                                    else:
                                                        cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','P','{}','yes')".format(i,j,date,cow))
                                                        mm.commit()
                                                        print("  attendance given")
                                                break
                                            elif alp=='a' or alp=='A':
                                                cc.execute("SELECT count(admno) FROM attendance WHERE admno like '{}' and dat='{}'".format(admn,date))
                                                for j in cc.fetchone():
                                                    if j==1:
                                                        cc.execute("update attendance set attendance='A' where dat='{}' and admno={}".format(date,admn))
                                                        print(" attendance given")
                                                    else:
                                                        cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','A','{}','yes')".format(i,j,date,cow))
                                                        mm.commit()
                                                        print("  attendance given")
                                                break
                                            else:
                                                print("invalid enter correct option")
                                                continue
                        pk="break"
                    elif i==1:
                        if admno.isdigit():
                            cc.execute("SELECT name FROM studdetail WHERE admno like '{}' ".format(admno))
                            for k in cc.fetchone():
                                print("name:",k)
                        else:
                            cc.execute("SELECT admno FROM studdetail WHERE name like '%{}%' ".format(admno))
                            for k in cc.fetchone():
                                print("admno:",k)
                        cc.execute("SELECT admno FROM studdetail WHERE admno like '{}' or name like'%{}%' ".format(admno,admno))
                        for i in cc.fetchone():
                            checkfees(i)
                            cc.execute("SELECT name FROM studdetail WHERE admno like '{}' or name like'%{}%' ".format(admno,admno))
                            for j in cc.fetchone():
                                cc.execute("SELECT course FROM studdetail WHERE admno like '{}' or name like'%{}%' ".format(admno,admno))
                                for k in cc.fetchone():
                                    if k=='python':
                                        cow='py'
                                    elif k=='codemonkey':
                                        cow='cm'
                                    while True:
                                        alp=input("attendance(p/a):")
                                        if alp=='P' or alp=='p':
                                            cc.execute("SELECT count(admno) FROM attendance WHERE admno like '{}' and dat='{}'".format(admno,date))
                                            for j in cc.fetchone():
                                                if j==1:
                                                    cc.execute("update attendance set attendance='p' where dat='{}' and admno={}".format(date,admno))
                                                    print(" attendance given")
                                                else:
                                                    cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','P','{}','yes')".format(i,j,date,cow))
                                                    mm.commit()
                                                    print("  attendance given")
                                            break
                                        elif alp=='a' or alp=='A':
                                            cc.execute("SELECT count(admno) FROM attendance WHERE admno like '{}' and dat='{}'".format(admno,date))
                                            for j in cc.fetchone():
                                                if j==1:
                                                    cc.execute("update attendance set attendance='A' where dat='{}' and admno={}".format(date,admno))
                                                    print(" attendance given")
                                                else:
                                                    cc.execute("INSERT INTO attendance VALUES ('{}','{}','{}','A','{}','yes')".format(i,j,date,cow))
                                                    mm.commit()
                                                    print("  attendance given")
                                            break
                                        else:
                                            print("invalid enter correct option")
                                            continue
                        pk="break"
                    else:
                        print(" invalid detail")
                        pk=" not break"
                if pk=="break":
                    break
        elif nut=="give yesterday attendance":
            todays = datetime.now()
            dates= todays - timedelta(days=1)
            date = dates.date()
            days = dates.strftime('%A')
            giveattendance(days,date)
        elif nut=="give todays PROGRESS":
            print("")
            print("    TODAYS PROGRESS")
            cc.execute("SELECT count(s.admno) FROM attendance s WHERE course='cm' AND dat = CURDATE() and attendance='P' AND s.admno NOT IN (SELECT admno FROM progress WHERE dat = CURDATE()) ORDER BY s.NAME")
            for i in cc.fetchone():
                if i!=0:
                    print("   codeMonkey students")
                    print("")
                    cc.execute("SELECT s.admno FROM attendance s WHERE course='cm' AND dat = CURDATE() and attendance='P' AND s.admno NOT IN (SELECT admno FROM progress WHERE dat = CURDATE()) ORDER BY s.NAME")
                    for i in cc.fetchall():
                        cc.execute("select name from studdetail where admno='{}'".format(i[0]))
                        for j in cc.fetchone():
                            print("admno:",i[0])
                            print("name :",j)
                            while True:
                                prog=input("enter progress:")
                                while True:
                                    end=input("submit progress (y/n):")
                                    if end=="y" or end=="Y":
                                        cc.execute("select extra from attendance where dat=curdate() and admno='{}'".format(i[0]))
                                        for ijk in cc.fetchone():
                                            cc.execute("INSERT INTO progress VALUES ({},'{}',curdate(),'{}','cm','{}')".format(i[0],j,prog,ijk))
                                            mm.commit()
                                        pk="break"
                                        break
                                    elif end=="n" or end=="N":
                                        pk="nobreak"
                                        break
                                    else:
                                        print("invalid option")
                                        continue
                                if pk=="break":
                                    break
            cc.execute("SELECT count(s.admno) FROM attendance s WHERE course='py' AND dat = CURDATE() and attendance='P' AND s.admno NOT IN (SELECT admno FROM progress WHERE dat = CURDATE()) ORDER BY s.NAME")
            for i in cc.fetchone():
                if i!=0:
                    print("   python students")
                    print("")
                    cc.execute("SELECT s.admno FROM attendance s WHERE course='py' AND dat = CURDATE() and attendance='P' AND s.admno NOT IN (SELECT admno FROM progress WHERE dat = CURDATE()) ORDER BY s.NAME")
                    for i in cc.fetchall():
                        cc.execute("select name from studdetail where admno='{}'".format(i[0]))
                        for j in cc.fetchone():
                            print("admno:",i[0])
                            print("name :",j)
                            while True:
                                prog=input("enter progress:")
                                while True:
                                    end=input("submit progress (y/n):")
                                    if end=="y" or end=="Y":
                                        
                                        cc.execute("select extra from attendance where dat=curdate() and admno='{}'".format(i[0]))
                                        for ijk in cc.fetchone():
                                            cc.execute("INSERT INTO progress VALUES ({},'{}',curdate(),'{}','py','{}')".format(i[0],j,prog,ijk))
                                            mm.commit()
                                        pk="break"
                                        break
                                    elif end=="n" or end=="N":
                                        pk="nobreak"
                                        break 
                                    else:
                                        print("invalid option")
                                        continue
                                if pk=="break":
                                    break
            print("")                    
            print("  student progress given")
            print("")
            overallstuprogress(datetime.now().date())
        elif nut=="move to main menu":
            break
        elif nut=="EXIT":
            pk="break"
            break
        else:                  
            print("  invalid option")
            continue#feed student detail end
def stupersonaldetail():
    def dropstu(admno):
        cc.execute("SELECT status FROM droppedstudent WHERE admno like '{}' ".format(admno))
        for j in cc.fetchone():
            print("")
            if j=='finished':
                aldo=j
                print("   FINISHED STUDENT")
            else:
                print("   DROPPED STUDENT")
        print("")
        print("ADMNO                :",admno)
        cc.execute("SELECT name FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("NAME                 :",k)
        cc.execute("SELECT course FROM droppedstudent WHERE admno like {} ".format(admno))
        for kkk in cc.fetchone():
            print("COURSE               :",kkk)
        if kkk=="codemonkey":
            cc.execute("SELECT id FROM codemonkeyid WHERE admno like {} ".format(admno))
            for k in cc.fetchone():
                print("CODEMONKEY ID       :",k)
            cc.execute("SELECT password FROM codemonkeyid WHERE admno like {} ".format(admno))
            for k in cc.fetchone():
                print("CODEMONKEY password :",k)
        cc.execute("SELECT attendance FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("ATTENDANCE           :",k,"%")
        cc.execute("SELECT average FROM droppedstudent WHERE admno like {} ".format(admno))
        for kkk in cc.fetchone():
            print("AVERAGE              :",kkk)
        cc.execute("SELECT DOA FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("DATE OF ADMNISION    :",k)
        if aldo=='dropped':
            cc.execute("SELECT lastprog FROM droppedstudent WHERE admno like {} ".format(admno))
            for k in cc.fetchone():
                print("LAST PROGRESS       :",k)
            cc.execute("SELECT reason FROM droppedstudent WHERE admno like {} ".format(admno))
            for k in cc.fetchone():
                print("REASON FOR DROPPING :",k)
        cc.execute("SELECT DOA FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("DATE OF ADMNISION    :",k)
        cc.execute("SELECT droppedat FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("DATE OF FINISHED     :",k)
        cc.execute("SELECT phno FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("PHONE NO             :",k)
        cc.execute("SELECT AGE FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("AGE                  :",k)
        cc.execute("SELECT PARENTNAME FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("PARENT NAME          :",k)
        cc.execute("SELECT DOB FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("DATE OF BIRTH        :",k)
        cc.execute("SELECT SCHOOL FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("SCHOOL               :",k)
        cc.execute("SELECT DOA FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("DATE OF ADMNISION    :",k)
        cc.execute("SELECT EMAILID FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("EMAIL ID             :",k)
        cc.execute("SELECT ADDRESS FROM droppedstudent WHERE admno like {} ".format(admno))
        for k in cc.fetchone():
            print("ADDRESS              :",k)
    while True:
        admno=input("ENTER admno(or)name:")
        cc.execute("SELECT count(admno) FROM droppedstudent WHERE name LIKE '%{}%' or admno like '{}' ".format(admno,admno))
        for j in cc.fetchone():
            asjk=j
        cc.execute("SELECT count(admno) FROM studdetail WHERE name LIKE '%{}%' or admno like '{}' ".format(admno,admno))
        for i in cc.fetchone():
            if i>1:
                admn=int(input("enter admno:"))
                cc.execute("SELECT count(admno) FROM studdetail WHERE admno like {} ".format(admn))
                for i in cc.fetchone():
                    if i==1:
                            admno=admn
                            llo='break'
                            kko="yes"
                    else:
                        print("invalid admno")
                        llo='no'
                        kko="no"
            elif i==1:
                if admno.isdigit():
                    cc.execute("SELECT name FROM studdetail WHERE admno like '{}' ".format(admno))
                    for k in cc.fetchone():
                        print("name:",k)
                        llo='break'
                        kko="yes"
                else:
                    cc.execute("SELECT admno FROM studdetail WHERE name like '%{}%' ".format(admno))
                    for k in cc.fetchone():
                        print("admno:",k)
                        admno=k
                        llo='break'
                        kko="yes"
            elif j==1:
                if admno.isdigit():
                    dropstu(admno)
                    llo='break'
                    kko="no"
                    return('NObreak')
                else:
                    cc.execute("SELECT admno FROM droppedstudent WHERE name like '%{}%' ".format(admno))
                    for k in cc.fetchone():
                        dropstu(k)
                        llo='break'
                        kko="no"
                        return('NObreak')
            elif j>1:
                admn=int(input("enter admno:"))
                cc.execute("SELECT count(admno) FROM droppedstudent WHERE admno like {} ".format(admn))
                for i in cc.fetchone():
                    if i==1:
                        dropstu(admn)
                        llo='break'
                        kko="no"
                        return('NObreak')
                    else:
                        print("invalid admno")
                        llo='no'
                        kko="no"
                        return('NObreak')
            else:
                print(" invalid detail")
                llo='no'
                kko="no"
        if llo=='break':
            break
    if kko=='yes':
        while True:
            print("")
            print("   OPTION")
            cc.execute("select onoff from settings where sett='daily progress'")
            for i in cc.fetchone():
                if i=="on":
                    print("A) DETAIL")
                    print("B) PROGRESS")
                    print("C) ATTENDANCE")
                    print("D) FEE DETAIL")
                    print("E) MOVE TO MAIN MENU")
                    print("F) EXIT")
                else:
                    print("")
                    print("A) DETAIL")
                    print("B) ATTENDANCE")
                    print("C) FEE DETAIL")
                    print("D) MOVE TO MAIN MENU")
                    print("E) EXIT")
                kun=input("enter the OPTION you need(eg.a):")
                if i=="on":
                    if kun=='a' or kun=='A':
                       kun='DETAIL'
                    elif kun=='b' or kun=='B':
                       kun='PROGRESS'
                    elif kun=='c' or kun=='C':
                       kun='ATTENDANCE'
                    elif kun=='d' or kun=='D':
                       kun='FEE DETAIL'
                    elif kun=='e' or kun=='E':
                       kun='MOVE TO MAIN MENU'
                    elif kun=='f' or kun=='F':
                       kun='EXIT'
                    else:
                        print("   INVALID OPTION")
                        kun='nobreak'
                else:
                    if kun=='a' or kun=='A':
                       kun='DETAIL'
                    elif kun=='b' or kun=='B':
                       kun='ATTENDANCE'
                    elif kun=='c' or kun=='C':
                       kun='FEE DETAIL'
                    elif kun=='d' or kun=='D':
                       kun='MOVE TO MAIN MENU'
                    elif kun=='e' or kun=='E':
                       kun='EXIT'
                    else:
                        print("   INVALID OPTION")
                        kun='nobreak'       
            if kun=='DETAIL':
                print("    STUDENT DETAIL")
                print("ADMNO               :",admno)
                cc.execute("SELECT name FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("NAME                :",k)
                cc.execute("SELECT course FROM studdetail WHERE admno like {} ".format(admno))
                for kkk in cc.fetchone():
                    print("COURSE              :",kkk)
                cc.execute("SELECT DAYSCOMING FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("DAYS COMING         :",k)
                if kkk=="codemonkey":
                    cc.execute("SELECT id FROM codemonkeyid WHERE admno like {} ".format(admno))
                    for k in cc.fetchone():
                        print("CODEMONKEY ID       :",k)
                    cc.execute("SELECT password FROM codemonkeyid WHERE admno like {} ".format(admno))
                    for k in cc.fetchone():
                        print("CODEMONKEY password :",k)
                cc.execute("select onoff from settings where sett='daily progress'")
                for i in cc.fetchone():
                    if i=="on":
                        cc.execute("select max(progress) from progress where admno like {} ".format(admno))
                        for iz in cc.fetchone():
                            print('PROGRESS            :',iz)
                cc.execute("SELECT phno FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("PHONE NO            :",k)
                cc.execute("SELECT AGE FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("AGE                 :",k)
                cc.execute("SELECT PARENTNAME FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("PARENT NAME         :",k)
                cc.execute("SELECT DOB FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("DATE OF BIRTH       :",k)
                cc.execute("SELECT SCHOOL FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("SCHOOL              :",k)
                cc.execute("SELECT DOA FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("DATE OF ADMNISION   :",k)
                cc.execute("SELECT EMAILID FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("EMAIL ID            :",k)
                cc.execute("SELECT ADDRESS FROM studdetail WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("ADDRESS             :",k)
            elif kun=='PROGRESS':
                def perprog(admno,month,year):
                    print("    ",month,"-",year,"progress")
                    cc.execute("select count(progress) from progress where admno='{}' and month(dat)='{}' and year(dat)='{}'".format(admno,month,year))
                    for i in cc.fetchone():
                        if i!=0:
                            cc.execute("select dat,progress from progress where admno='{}' and month(dat)='{}' and year(dat)='{}'".format(admno,month,year))
                            table()
                            cc.execute("select count(attendance) from attendance where admno='{}' and month(dat)='{}' and year(dat)='{}' and attendance ='p' and extra='no'".format(admno,month,year))
                            for ikos in cc.fetchone():
                                cc.execute("select count(attendance) from attendance where admno='{}' and month(dat)='{}' and year(dat)='{}' AND attendance ='a' and extra='no'".format(admno,month,year))
                                for jkos in cc.fetchone():
                                    cc.execute("select count(attendance) from attendance where admno='{}' and month(dat)='{}' and year(dat)='{}' and extra='yes'".format(admno,month,year))
                                    for kkos in cc.fetchone():
                                        print("")    
                                        print("no of codemonkey students present:",ikos)
                                        print("no of codemonkey students absent :",jkos)
                                        print(" no of codemonkey extra students :",kkos)
                        else:
                            print("the progress was not given in the month")   
                cc.execute("select count(progress) from progress where admno='{}' and month(dat)=month(curdate()) and year(dat)=year(curdate())".format(admno))
                for i in cc.fetchone():
                    if i!=0:
                        nooo=datetime.now()
                        month=nooo.month
                        year=nooo.year
                        perprog(admno,month,year)
                    else:
                        nooo=datetime.now()
                        month=nooo.month-1
                        if nooo.month==1:
                            year=nooo.year-1
                        else:
                            year=nooo.year
                        perprog(admno,month,year)
                while True:
                    ssd=input(" SEE OTHER MONTHS PROGRESS Y(or)N:")
                    if ssd =='y' or ssd=='Y':
                        while True:
                            ass=int(input("enter month number:"))
                            if ass>12:
                                print(" enter the month number correctly") 
                            else:
                                break
                        while True:
                            ask=int(input("enter year :"))
                            nooo=datetime.now()
                            year=nooo.year
                            if ask<2023 or ask>year:
                                print(" enter the year correctly")
                            else:
                                perprog(admno,ass,ask)
                                break
                    elif ssd =='n' or ssd=='N':
                        break
                    else:
                        print("invalid option")
            elif kun=='ATTENDANCE':
                def PERATTEN(admno,month,year):
                    print("    ",month,"-",year,"ATTENDANCE")
                    cc.execute("select count(ATTENDANCE) from ATTENDANCE where admno='{}' and month(dat)='{}' and year(dat)='{}'".format(admno,month,year))
                    for i in cc.fetchone():
                        if i!=0:
                            cc.execute("select dat,ATTENDANCE from ATTENDANCE where admno='{}' and month(dat)='{}' and year(dat)='{}'".format(admno,month,year))
                            table()
                            cc.execute("select count(attendance) from attendance where admno='{}' and month(dat)='{}' and year(dat)='{}' and attendance ='p' and extra='no'".format(admno,month,year))
                            for ikos in cc.fetchone():
                                cc.execute("select count(attendance) from attendance where admno='{}' and month(dat)='{}' and year(dat)='{}' AND attendance ='a' and extra='no'".format(admno,month,year))
                                for jkos in cc.fetchone():
                                    cc.execute("select count(attendance) from attendance where admno='{}' and month(dat)='{}' and year(dat)='{}' and extra='yes'".format(admno,month,year))
                                    for kkos in cc.fetchone():
                                        print("")    
                                        print("no of codemonkey students present:",ikos)
                                        print("no of codemonkey students absent :",jkos)
                                        print(" no of codemonkey extra students :",kkos)
                        else:
                            print("the ATTENDANCE was not given in the month")   
                cc.execute("select count(ATTENDANCE) from ATTENDANCE where admno='{}' and month(dat)=month(curdate()) and year(dat)=year(curdate())".format(admno))
                for i in cc.fetchone():
                    if i!=0:
                        nooo=datetime.now()
                        month=nooo.month
                        year=nooo.year
                        PERATTEN(admno,month,year)
                    else:
                        nooo=datetime.now()
                        month=nooo.month-1
                        if nooo.month==1:
                            year=nooo.year-1
                        else:
                            year=nooo.year
                        PERATTEN(admno,month,year)
                while True:
                    ssd=input(" SEE OTHER MONTHS ATTENDANCE Y(or)N:")
                    if ssd =='y' or ssd=='Y':
                        while True:
                            ass=int(input("enter month number:"))
                            if ass>12:
                                print(" enter the month number correctly") 
                            else:
                                break
                        while True:
                            ask=int(input("enter year :"))
                            nooo=datetime.now()
                            year=nooo.year
                            if ask<2023 or ask>year:
                                print(" enter the year correctly")
                            else:
                                PERATTEN(admno,ass,ask)
                                break
                    elif ssd =='n' or ssd=='N':
                        break
                    else:
                        print("invalid option")
            elif kun=='FEE DETAIL':
                cc.execute("select count(admno) from fees where admno='{}'".format(admno))
                for i in cc.fetchone():
                    if i!=0:
                        cc.execute("select dat,costgiven from fees where admno='{}'".format(admno))
                        table()
                        cc.execute("select sum(costgiven) from fees where admno='{}'".format(admno))
                        for ikos in cc.fetchone():
                            cc.execute("select notgivenmonth from studdetail where admno='{}'".format(admno))
                            for kkos in cc.fetchone():
                                print("")    
                                print("TOTAL COST GIVEN            :",ikos)
                                print("NO OF MONTHS FEES NOT GIVEN :",kkos)
                    else:
                        print("")
                        print("   NO COST GIVEN TILL NOW")
                continue
            elif kun=='MOVE TO MAIN MENU':
                return('NObreak')
                break
            elif kun=='EXIT':
                return('break')
                break
            else:
               print("invalid option")
def changestupersonaldetail():
    while True:
        admno=input("ENTER admno(or)name:")
        cc.execute("SELECT count(admno) FROM studdetail WHERE name LIKE '%{}%' or admno like '{}' ".format(admno,admno))
        for i in cc.fetchone():
            if i>1:
                admn=int(input("enter admno:"))
                cc.execute("SELECT count(admno) FROM studdetail WHERE admno like {} ".format(admn))
                for i in cc.fetchone():
                    if i==1:
                            admno=admn
                            llo='break'
                            kko="yes"
                    else:
                        print("invalid admno")
                        llo='no'
                        kko="no"
            elif i==1:
                if admno.isdigit():
                    cc.execute("SELECT name FROM studdetail WHERE admno like '{}' ".format(admno))
                    for k in cc.fetchone():
                        print("name:",k)
                        llo='break'
                        kko="yes"
                else:
                    cc.execute("SELECT admno FROM studdetail WHERE name like '%{}%' ".format(admno))
                    for k in cc.fetchone():
                        print("admno:",k)
                        admno=k
                        llo='break'
            else:
                print(" invalid detail")
                llo='no'
                kko='no'
        if llo=='break':
            break
    if kko=='yes':
        while True:
            print("")
            print("   OPTION")
            print("A) FEES DETAIL")
            print("B) PENDING FEES MONTH")
            print("C) STUDENT COMING DAYS")
            cc.execute("SELECT COURSE FROM studdetail WHERE ADMNO like '{}' ".format(admno))
            for k in cc.fetchone():
                if k=='codemonkey':
                    print("D) CHANGE CODEMONKEY ID")
                    print("E) CHANGE PHONE NUMBER")
                    print("F) CHANGE EMAIL ID")
                    print("G) STUDENT FINISHED(OR)DROPPED")
                    print("H) MOVE TO MAIN MENU")
                    print('I) EXIT')
                else:
                    print("D) CHANGE PHONE NUMBER")
                    print("E) CHANGE EMAIL ID")
                    print("F) STUDENT FINISHED(OR)DROPPED")
                    print("G) MOVE TO MAIN MENU")
                    print('H) EXIT')
            print("")
            asus=input('ENTER THE OPTION you need(eg.a):')
            if asus=='a' or asus=='A':
                cc.execute("select notgivenmonth from studdetail where admno={} ".format(admno))
                for i in cc.fetchone():
                    print("NO.OF.MONTHS COST NOT GIVEN:",i)
                    while True:
                        mmoo=int(input('ENTER AMOUNT GIVEN:'))
                        if mmoo>500:
                            if i==1 or i==0:
                                cc.execute("update studdetail set notgivenmonth=0 where admno={}".format(admno))
                                mm.commit()
                            else:
                                while True:
                                    kmkmkm=int(input("ENTER AMOUNT PENDING MONTHS:"))
                                    if kmkmkm<i:     
                                        cc.execute("update studdetail set notgivenmonth={} where admno={}".format(kmkmkm,admno))
                                        mm.commit()
                                        break
                                    else:
                                        print("ALREADY THE STUDENT HAS",i,"MONTHS PENDING ONLY")
                            cc.execute("SELECT name FROM studdetail WHERE admno like '{}' ".format(admno))
                            for kj in cc.fetchone():
                                cc.execute("SELECT course FROM studdetail WHERE admno like '{}' ".format(admno))
                                for kkj in cc.fetchone():
                                    if kkj=='codemonkey':
                                        kkj='cm'
                                    else:
                                        kkj='py'
                                    cc.execute("insert into fees values('{}','{}',curdate(),'{}',{})".format(admno,kj,kkj,mmoo))
                                    print("THE AMOUNT HAS BEEN ENTERD SUCCESFULLY")
                            break
                        else:
                            print(" ENTER THE AMOUNT CORRECTLY")
            elif asus=='b' or asus=='B':
                cc.execute("select notgivenmonth from studdetail where admno={} ".format(admno))
                for i in cc.fetchone():
                    print("NO.OF.MONTHS COST NOT GIVEN:",i)
                kmkmkm=int(input("ENTER AMOUNT PENDING MONTHS:"))
                cc.execute("update studdetail set notgivenmonth={} where admno={}".format(kmkmkm,admno))
                mm.commit()
                print("THE PENDING MONTHS WERE SAVED")
            elif asus=='C' or asus=='c':    
                cc.execute("select dayscoming from studdetail where admno={} ".format(admno))
                for i in cc.fetchone():
                    print("STUDENT COMING DAYS :",i)
                nog=""
                while True:
                    print(" DAYS")
                    print("1) MONDAY")
                    print("2) TUESDAY")
                    print("3) WEDNESDAY")
                    print("4) THURSDAY")
                    print("5) FRIDAY")
                    print("6) SATURDAY")
                    print("7) SUNDAY")
                    lolo=input("ENTER THE DAYS (eg: 1,2,3) :")
                    for z in lolo:
                        if z=="1":
                            nog+="MONDAY,"
                        elif z=='2':
                            nog+="TUESDAY,"
                        elif z=='3':
                            nog+="WEDNESDAY,"
                        elif z=='4':
                            nog+="THURSDAY,"
                        elif z=='5':
                            nog+="FRIDAY,"
                        elif z=='6':
                            nog+="SATURDAY,"
                        elif z=='7':
                            nog+="SUNDAY,"
                    print(" SELECTED DAYS:",nog)
                    while True:
                        nogl=input("SELECTED DAYS ARE CORRECT (Y/N):")
                        if nogl=='y' or nogl=='Y':
                            cc.execute("update studdetail set dayscoming='{}' where admno={}".format(nog,admno))
                            mm.commit()
                            pk="break"
                            break
                        elif nogl=='n' or nogl=='N':
                            nog=''
                            pk="continue"
                            break
                        else:
                            print(" invalid option")
                    if pk=='break':
                        break
            cc.execute("SELECT COURSE FROM studdetail WHERE ADMNO like '{}' ".format(admno))
            for k in cc.fetchone():
                if k=='codemonkey':
                    if asus=='d' or asus=='D':
                        asus="CHANGE CODEMONKEY ID"
                    elif asus=='e' or asus=='E':
                        asus="CHANGE PHONE NUMBER"
                    elif asus=='f' or asus=='F':
                        asus="CHANGE EMAIL ID"
                    elif asus=='g' or asus=='G':
                        asus="STUDENT FINISHED(OR)DROPPED"
                    elif asus=='h' or asus=='H':
                        asus="MOVE TO MAIN MENU"
                    elif asus=='i' or asus=='I':
                        asus="EXIT"
                else:
                    if asus=='d' or asus=='D':
                        asus="CHANGE PHONE NUMBER"
                    elif asus=='E' or asus=='e':
                        asus="CHANGE EMAIL ID"
                    elif asus=='F' or asus=='f':
                        asus="STUDENT FINISHED(OR)DROPPED"
                    elif asus=='g' or asus=='G':
                        asus="MOVE TO MAIN MENU"
                    elif asus=='h' or asus=='H':
                        asus="EXIT"
            if asus=="CHANGE CODEMONKEY ID":
                cc.execute("SELECT id FROM codemonkeyid WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("CODEMONKEY ID       :",k)
                cc.execute("SELECT password FROM codemonkeyid WHERE admno like {} ".format(admno))
                for k in cc.fetchone():
                    print("CODEMONKEY password :",k)
                while True:
                    gbo=input("ENTER NEW CODEMONKEY ID:")
                    while True:
                        nogl=input("ID ENTERED CORRECTLY(Y/N):")
                        if nogl=='y' or nogl=='Y':
                            while True:
                                gbod=input("ENTER NEW CODEMONKEY PASSWORD:")
                                while True:
                                    nogl=input("PASSWORD ENTERED CORRECTLY(Y/N):")
                                    if nogl=='y' or nogl=='Y':
                                        cc.execute("update codemonkeyid set id='{}' where admno={}".format(gbo,admno))
                                        mm.commit()
                                        cc.execute("update codemonkeyid set password='{}' where admno={}".format(gbod,admno))
                                        mm.commit()
                                        print("THE ID AND PASSWORD CHANGED SUCESSFULLY")
                                        po="break"
                                        break
                                    elif nogl=='n' or nogl=='N':
                                        po="continue"
                                        break
                                    else:
                                        print(" invalid option")
                                if po=="break":
                                    break      
                            pk="break"
                            break
                        elif nogl=='n' or nogl=='N':
                            pk="continue"
                            break                            
                        else:
                            print(" invalid option")
                    if pk=="break":
                        break
            elif asus=="CHANGE PHONE NUMBER":
                cc.execute("select phno from studdetail where admno={} ".format(admno))
                for i in cc.fetchone():
                    print("OLD PHONE NUMBER :",i)
                while True:
                    gbod=input("ENTER NEW PHONE NUMBER :")
                    if len(gbod)!=10:
                        print("")
                        print(" INVALID PHONE NUMBER")
                        print("")
                        continue
                    while True:
                        nogl=input("PHONE NUMBER ENTERED CORRECTLY(Y/N):")
                        if nogl=='y' or nogl=='Y':
                            cc.execute("update STUDDETAIL set PHNO={} where admno={}".format(gbod,admno))
                            mm.commit()
                            print("")
                            print(" PHONE NUMBER CHANGED SUCESSFULLY")
                            po="break"
                            break
                        elif nogl=='n' or nogl=='N':
                            po="continue"
                            break
                        else:
                                print(" invalid option")
                    if po=="break":
                        break
            elif asus=="CHANGE EMAIL ID":
                cc.execute("select EMAILID from studdetail where admno={} ".format(admno))
                for i in cc.fetchone():
                    print("OLD EMAIL ID  :",i)
                while True:
                    gbod=input("ENTER NEW EMAIL ID :")
                    while True:
                        nogl=input("EMAIL ID ENTERED CORRECTLY(Y/N):")
                        if nogl=='y' or nogl=='Y':
                            cc.execute("update STUDDETAIL set EMAILID='{}' where admno={}".format(gbod,admno))
                            mm.commit()
                            print("")
                            print(" EMAIL ID CHANGED SUCESSFULLY")
                            po="break"
                            break
                        elif nogl=='n' or nogl=='N':
                            po="continue"
                            break
                        else:
                                print(" invalid option")
                    if po=="break":
                        break
            elif asus=="STUDENT FINISHED(OR)DROPPED":
                print("ADMISSION NUMBER:",admno)
                cc.execute("SELECT name FROM studdetail WHERE admno like '{}' ".format(admno))
                for kaw in cc.fetchone():
                    print("NAME            :",kaw)
                cc.execute("SELECT COURSE FROM studdetail WHERE admno like '{}' ".format(admno))
                for kow in cc.fetchone():
                    print("COURSE          :",kow)
                while True:
                    print("1) FINISHED")
                    print("2) DROPPED")
                    drop=input("ENTER THE STATUS :")
                    if drop=="1":
                        drop="FINISHED"
                        break
                    elif drop=="2":
                        drop="DROPPED"
                        break
                    else:
                        print(  "invalid option")
                        continue
                print("   ",drop,"DATE")
                drodat=tocheckdate()       
                while True:
                    per=int(input("AVERAGE PERCENTAGE STUDENT SCORED OUT OF 100%:"))
                    if per>100:
                        print("  ENTER THE PERCENTAGE FOR 100%")
                        continue
                    else:
                        break
                if drop=='dropped':
                    while True:
                        reason=input("REASON FOR NOT FINISHED COURSE:")
                        while True:
                            nogl=input("REASON WAS ENTERED CORRECTLY(Y/N):")
                            if nogl=='y' or nogl=='Y':
                                zzz="break"
                                break
                            elif nogl=='n' or nogl=='N':
                                zzz='no'
                                continue
                            else:
                                print("INVALID OPTION")
                        if zzz=='break':
                            break
                    cc.execute("SELECT onoff FROM settings WHERE sett='daily progress'")
                    for k in cc.fetchone():
                        if k=='off':
                            while True:
                                last=input("STUDENT LEARNED LAST LESSON")
                                while True:
                                    nogl=input("LESSON WAS ENTERED CORRECTLY(Y/N):")
                                    if nogl=='y' or nogl=='Y':
                                        zzz="break"
                                        break
                                    elif nogl=='n' or nogl=='N':
                                        zzz='no'
                                        continue
                                    else:
                                        print("INVALID OPTION")
                                if zzz=='break':
                                    break
                        else:
                            cc.execute("SELECT max(progress) FROM progress WHERE admno={}".format(admno))
                            for last in cc.fetchone():
                                last=last
                cc.execute("SELECT notgivenmonth FROM studdetail WHERE admno={}".format(admno))
                for kqq in cc.fetchone():
                    if kqq!=0:
                        print("COST PENDING MONTHS:",kqq)
                        while True:
                            cost=int(input("COST PENDING  :"))
                            while True:
                                nogl=input("COST WAS ENTERED CORRECTLY(Y/N):")
                                if nogl=='y' or nogl=='Y':
                                    zzz="break"
                                    break
                                elif nogl=='n' or nogl=='N':
                                    zzz='no'
                                    continue
                                else:
                                    print("INVALID OPTION")
                            if zzz=='break':
                                break
                    else:
                        cost=0
                cc.execute("SELECT phno FROM studdetail WHERE admno={}".format(admno))
                for phno in cc.fetchone():
                    phno=phno
                cc.execute("SELECT age FROM studdetail WHERE admno={}".format(admno))
                for age in cc.fetchone():
                    age=age
                cc.execute("SELECT parentname FROM studdetail WHERE admno={}".format(admno))
                for parentname in cc.fetchone():
                    parentname=parentname
                cc.execute("SELECT dob FROM studdetail WHERE admno={}".format(admno))
                for dob in cc.fetchone():
                    dob=dob
                cc.execute("SELECT school FROM studdetail WHERE admno={}".format(admno))
                for school in cc.fetchone():
                    school=school
                cc.execute("SELECT doa FROM studdetail WHERE admno={}".format(admno))
                for doa in cc.fetchone():
                    doa=doa
                cc.execute("SELECT emailid FROM studdetail WHERE admno={}".format(admno))
                for emailid in cc.fetchone():
                    emailid=emailid
                cc.execute("SELECT address FROM studdetail WHERE admno={}".format(admno))
                for address in cc.fetchone():
                    address=address
                cc.execute("SELECT (COUNT(CASE WHEN attendance.attendance = 'p' THEN 1 END) * 100) / COUNT(*) FROM attendance WHERE admno = '{}'".format(admno))
                for attendance in cc.fetchone():
                    attendance=attendance
                cc.execute("DELETE FROM studdetail WHERE admno ={}".format(admno))
                mm.commit()
                cc.execute("DELETE FROM attendance WHERE admno ={}".format(admno))
                mm.commit()
                cc.execute("DELETE FROM progress WHERE admno ={}".format(admno))
                mm.commit()
                if drop=='dropped':
                    cc.execute("insert into droppedstudent values ({},'{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(admno,kaw,drop,drodat,attendance,per,reason,kow,phno,age,parentname,dob,school,doa,last,emailid,address,cost))
                else:
                    cc.execute("insert into droppedstudent (admno,name,status,droppedat,attendance,average,course,phno,age,parentname,dob,school,doa,emailid,address,bendingcost) values ({},'{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}')".format(admno,kaw,drop,drodat,attendance,per,kow,phno,age,parentname,dob,school,doa,emailid,address,cost))
                mm.commit()
                print("THE STUDENT HAS BEEN",drop,"THE CLASS SUCCESFULLY")
                return('nobreak')
                break
            elif asus=="MOVE TO MAIN MENU":
                return('nobreak')
                break
            elif asus=="EXIT":
                return('break')
                break
            else:
                print("  INVALID OPTION")
def newstudent():
    while True:
        admno=input("ENTER ADMISSION NUMBER:")
        cc.execute("SELECT count(admno) FROM studdetail where admno={} ".format(admno))
        for i in cc.fetchone():
            cc.execute("SELECT count(admno) FROM droppedstudent where admno={} ".format(admno))
            for j in cc.fetchone():
                if i==0 and j==0:
                    po='break'
                else:
                    print(" THE ADMISSION NUMBER IS ALREADY GIVEN")
                    po='no'
        if po=='break':
            break
    while True:
        name=input("ENTER NAME :")
        while True:
            yes=input("ENTERED THE NAME CORRECTLY(Y/N)")
            if yes=='y' or yes=='Y':
                no='break'
                break
            elif yes=='n' or yes=='N':
                no='nobreak'
                break
            else:
                print("INVALID OPTION")
                no='nobreak'
        if no=='break':
            break
    while True:
        print("A) CODE MONKEY")
        print("B) PYTHON")
        course=input("COURSE:")
        if course=='a' or course=='A':
            course='codemonkey'
            break
        elif course=='b' or course=='B':
            course='python'
            break
        else:
            print(" INVALID OPTION")
    while True:
        phno=input("ENTER PHONE NUMBER:")
        if len(phno)!=10:
            print("INVALID PHONE NUMBER")
            continue
        else:
            break
    while True:
        age=input("ENTER AGE :")
        while True:
            yes=input("ENTERED THE AGE CORRECTLY(Y/N)")
            if yes=='y' or yes=='Y':
                no='break'
                break
            elif yes=='n' or yes=='N':
                no='nobreak'
                break
            else:
                print("INVALID OPTION")
                no='nobreak'
        if no=='break':
            break
    if course=="codemonkey":
        cou='cm'
        while True:
            codeid=input("ENTER NEW CODEMONKEY ID:")
            while True:
                nogl=input("ID ENTERED CORRECTLY(Y/N):")
                if nogl=='y' or nogl=='Y':
                    pk='break'
                    while True:
                        codepassword=input("ENTER NEW CODEMONKEY PASSWORD:")
                        while True:
                            nogl=input("PASSWORD ENTERED CORRECTLY(Y/N):")
                            if nogl=='y' or nogl=='Y':
                                print("THE ID AND PASSWORD ENTERD SUCESSFULLY")
                                po="break"
                                break
                            elif nogl=='n' or nogl=='N':
                                po="continue"
                                break
                            else:
                               print(" invalid option")
                        if po=="break":
                            break
                    break
                elif nogl=='n' or nogl=='N':
                    pk="no"
                    break
                else:
                    print("INVALID OPTION")
            if pk=='break':
                break
    while True:
        parentname=input("ENTER PARENTNAME :")
        while True:
            yes=input("ENTERED THE PARENTNAME CORRECTLY(Y/N)")
            if yes=='y' or yes=='Y':
                no='break'
                break
            elif yes=='n' or yes=='N':
                no='nobreak'
                break
            else:
                print("INVALID OPTION")
                no='nobreak'
        if no=='break':
            break
    print("   DATE OF BIRTH")
    dob=tocheckdate()
    print("   DATE OF ADMISSION")
    doa=tocheckdate()
    while True:
        school=input("SCHOOL :")
        while True:
            yes=input("ENTERED THE SCHOOL CORRECTLY(Y/N)")
            if yes=='y' or yes=='Y':
                no='break'
                break
            elif yes=='n' or yes=='N':
                no='nobreak'
                break
            else:
                print("INVALID OPTION")
                no='nobreak'
        if no=='break':
            break
    while True:
        email=input("EMAIL ID:")
        while True:
            yes=input("ENTERED THE EMAIL ID CORRECTLY(Y/N)")
            if yes=='y' or yes=='Y':
                no='break'
                break
            elif yes=='n' or yes=='N':
                no='nobreak'
                break
            else:
                print("INVALID OPTION")
                no='nobreak'
        if no=='break':
            break
    while True:
        address=input("ENTER ADDRESS :")
        while True:
            yes=input("ENTERED THE ADDRESS CORRECTLY(Y/N)")
            if yes=='y' or yes=='Y':
                no='break'
                break
            elif yes=='n' or yes=='N':
                no='nobreak'
                break
            else:
                print("INVALID OPTION")
                no='nobreak'
        if no=='break':
            break         
    nog=''
    while True:
        print(" DAYS COMING")
        print("1) MONDAY")
        print("2) TUESDAY")
        print("3) WEDNESDAY")
        print("4) THURSDAY")
        print("5) FRIDAY")
        print("6) SATURDAY")
        print("7) SUNDAY")
        lolo=input("ENTER THE DAYS (eg: 1,2,3) :")
        for z in lolo:
            if z=="1":
                nog+="MONDAY,"
            elif z=='2':
                nog+="TUESDAY,"
            elif z=='3':
                nog+="WEDNESDAY,"
            elif z=='4':
                nog+="THURSDAY,"
            elif z=='5':
                nog+="FRIDAY,"
            elif z=='6':
                nog+="SATURDAY,"
            elif z=='7':
                nog+="SUNDAY,"
        print(" SELECTED DAYS:",nog)
        while True:
            nogl=input("SELECTED DAYS ARE CORRECT (Y/N):")
            if nogl=='y' or nogl=='Y':
                dayscoming=nog
                pk="break"
                break
            elif nogl=='n' or nogl=='N':
                nog=''
                pk="continue"
                break
            else:
                print(" invalid option")
        if pk=='break':
            break
    while True:
        fees=int(input("FEES PAID:"))
        if fees<15000 or fees!=0:
            cc.execute("insert into fees values('{}','{}',curdate(),'{}',{})".format(admno,name,cou,fees))
            mm.commit()
            print("THE AMOUNT HAS BEEN SAVED SUCCESFULLY")
            break
        elif fees==0:
            break
        else:
            print("ENTER THE AMOUNT SUCCESFULLY")
            continue
    cc.execute("insert into studdetail values('{}','{}','{}','{}','{}','{}','{}','{}','{}','{}','{}',0,'{}')".format(admno,name,course,phno,age,parentname,dob,school,doa,email,address,dayscoming))
    mm.commit()
    cc.execute("insert codemonkeyid values ({},'{}','{}','{}')".format(admno,name,codeid,codepassword))
    mm.commit()
    print("   THE STUDENT DETAIL HAVE BEEN ADDED")
    return('nobreak')
def dataanalysis():
    print("")
    print("Generate data reports and analytics for institution")
    print("")
    print("          CODE MONKEY")
    print("")
    cc.execute("select count(admno) from studdetail where course='codemonkey'")
    for i in cc.fetchone():
         print(" NO OF STUDENTS LEARNING CODE MONKEY :",i)
    cc.execute("select count(admno) from droppedstudent where course='codemonkey' and status='finished'")
    for i in cc.fetchone():
        print(" NO OF STUDENTS FINISHED CODE MONKEY :",i)
    cc.execute("select count(admno) from droppedstudent where course='codemonkey' and status='dropped'")
    for i in cc.fetchone():
        print(" NO OF STUDENTS DROPPED  CODE MONKEY :",i)
    print("")
    print("          PYTHON")
    print("")
    cc.execute("select count(admno) from studdetail where course='python'")
    for i in cc.fetchone():
        print(" NO OF STUDENTS LEARNING PYTHON :",i)
    cc.execute("select count(admno) from droppedstudent where course='python' and status='finished'")
    for i in cc.fetchone():
        print(" NO OF STUDENTS FINISHED PYTHON :",i)
    cc.execute("select count(admno) from droppedstudent where course='python' and status='dropped'")
    for i in cc.fetchone():
        print(" NO OF STUDENTS DROPPED  PYTHON :",i)
    print("")
    print("          MONTHLY INCOME ")
    cc.execute("SELECT MONTH(dat) AS 'MONTH',SUM(CASE WHEN COURSE = 'CM' THEN COSTGIVEN ELSE 0 END) AS 'CODEMONKEY',SUM(CASE WHEN COURSE = 'PY' THEN COSTGIVEN ELSE 0 END) AS 'PYTHON',SUM(COSTGIVEN) AS 'TOTAL INCOME' FROM FEES WHERE YEAR(dat) = YEAR(CURDATE()) GROUP BY MONTH(dat) ORDER BY MONTH(dat)")
    table()
    print("")
    print("          YEARLY INCOME  ")
    cc.execute("SELECT YEAR(dat) as 'YEAR',SUM(CASE WHEN COURSE = 'CM' THEN COSTGIVEN ELSE 0 END) as 'CODEMONKEY',SUM(CASE WHEN COURSE = 'PY' THEN COSTGIVEN ELSE 0 END) as 'PYTHON',SUM(COSTGIVEN) AS 'TOTAL INCOME' FROM FEES GROUP BY YEAR(dat) ORDER BY YEAR(dat)")
    table()
    print("")
    print("                    STUDENT SCHOOL ")
    cc.execute("SELECT S.SCHOOL,(SELECT COUNT(ADMNO) FROM STUDDETAIL WHERE STUDDETAIL.SCHOOL = S.SCHOOL) AS 'LEARNING STUDENTS',(SELECT COUNT(ADMNO) FROM DROPPEDSTUDENT WHERE STATUS = 'FINISHED' AND DROPPEDSTUDENT.SCHOOL = S.SCHOOL) AS 'FINISHED STUDENTS',(SELECT COUNT(ADMNO) FROM DROPPEDSTUDENT WHERE STATUS = 'DROPPED' AND DROPPEDSTUDENT.SCHOOL = S.SCHOOL) AS 'DROPPED STUDENTS',((SELECT COUNT(ADMNO) FROM STUDDETAIL WHERE STUDDETAIL.SCHOOL = S.SCHOOL)+(SELECT COUNT(ADMNO) FROM DROPPEDSTUDENT WHERE DROPPEDSTUDENT.SCHOOL = S.SCHOOL)) AS 'TOTAL'FROM (SELECT SCHOOL FROM STUDDETAIL UNION SELECT SCHOOL FROM DROPPEDSTUDENT) S GROUP BY S.SCHOOL")
    table()
    print("")
    print(" STUDENTS DROPPING REASON ")
    cc.execute("SELECT reason,count(admno) as 'NO.OF.STUDENTS' FROM droppedstudent WHERE STATUS='DROPPED' group by reason")
    table()
    return('nobreak')
def modify(pn):
    cc.execute("SELECT  onoff FROM SETTINGS WHERE sett='daily progress'")
    for i in cc.fetchone():
        while True:
            print("")
            print("       OPTION")
            print("1) GIVING DAILY PROGRESS (",i,")")
            print("2) CHANGE ID & password")
            print("3) MOVE TO MAIN MENU")
            print("4) EXIT")
            mod=input(" ENTER OPTION:")
            if mod=='1':
                while True:
                    if i=='on':
                        day=input("YOU NEED TO OFF DAILY PROGRESS (Y/N):")
                    else:
                        day=input("YOU NEED TO ON DAILY PROGRESS (Y/N):")
                    if day=='y' or day=='Y':
                        if i=='on':
                            i='off'
                        else:
                            i='on'
                        cc.execute("update settings set onoff='{}' where sett='daily progress'".format(i))
                        print("CHANGED SUCCESFULLY")
                        break
                    elif day=='n' or day=='N':
                        break
                    else:
                        print("invalid option")
            elif mod=='2':
                cc.execute("SELECT id FROM password WHERE person='{}' ".format(pn))
                for k in cc.fetchone():
                    print("old ID       :",k)
                cc.execute("SELECT password FROM password WHERE person='{}' ".format(pn))
                for k in cc.fetchone():
                    print("CODEMONKEY password :",k)
                while True:
                    gbo=input("ENTER NEW ID:")
                    while True:
                        nogl=input("ID ENTERED CORRECTLY(Y/N):")
                        if nogl=='y' or nogl=='Y':
                            while True:
                                gbod=input("ENTER NEW PASSWORD:")
                                while True:
                                    nogl=input("PASSWORD ENTERED CORRECTLY(Y/N):")
                                    if nogl=='y' or nogl=='Y':
                                        cc.execute("update password set id='{}' WHERE person='{}'".format(gbo,pn))
                                        mm.commit()
                                        cc.execute("update password set password='{}' WHERE person='{}'".format(gbod,pn))
                                        mm.commit()
                                        print("THE ID AND PASSWORD CHANGED SUCESSFULLY")
                                        po="break"
                                        break
                                    elif nogl=='n' or nogl=='N':
                                        po="continue"
                                        break
                                    else:
                                        print(" invalid option")
                                if po=="break":
                                    break
                            pk="break"
                            break
                        elif nogl=='n' or nogl=='N':
                            pk="continue"
                            break                            
                        else:
                            print(" invalid option")
                    if pk=="break":
                        break
            elif mod=='3':
                return('nobreak')
                break
            elif mod=='4':
                return('break')
                break
            else:
                print("  INVALID OPTION")
#monthly checking
months=datetime.now().month
cc.execute("SELECT password FROM password WHERE person='month'")
for k in cc.fetchone():
    if int(k)!=months:
        cc.execute("update password set password='{}' where person='month'".format(months))
        mm.commit()
        cc.execute("update studdetail set notgivenmonth=notgivenmonth+1 ".format(months))
        mm.commit()
#coding starting 
print("                     welcome to zno management system")
p=signin(1)
while True:
    if pn=="md" or "staff":
        print("")
        print("      OPTIONS")
        print("1) see overall student detail")
        print("2) give overall student detail")
        print("3) student personal detail")
        print("4) change student personal detail")
        print("5) add new student")
        if pn=="staff":
            print("6) EXIT")
        if pn=="md":
            print("6) data analytics")
            print("7) modify settings")
            print("8) EXIT")
        nu=input("enter the OPTION you need(eg.1):")
        if nu=='1':
            ps=(allstudetail(1))
        elif nu=='2':
            feedoverallallstudetail()
        elif nu=='3':
            ps=stupersonaldetail()
        elif nu=='4':
            ps=changestupersonaldetail()
        elif nu=='5':
            ps=newstudent()
        elif nu=='6':
            if pn=="md":
                ps=dataanalysis()
            elif pn=="staff":
                ps='break'
        elif nu=='7':
            if pn=="md":
                ps=modify(pn)
            elif pn=="staff":
                print("INVALID OPTION")
                ps='nobreak'
        elif nu=='8':
            if pn=="md":
                ps='break'
            elif pn=="staff":
                print("INVALID OPTION")
                ps='nobreak'
        else:
            print("INVALID OPTION")
            ps='nobreak'
    if ps=='break':
        break
print("Thanks for using ZNO Management System")


    
