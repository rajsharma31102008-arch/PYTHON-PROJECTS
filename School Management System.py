import pandas as pd
from colorama import init,Fore,Style
from datetime import datetime,time,date
import mysql.connector 
import webbrowser
#create by raj sharma
def lost():
    print(Style.BRIGHT + Fore.RED + "logout page")
    s=input("school(s) video::\n:")   # fix: int() crashed on letters
    if s=="1":
        webbrowser.open("https://www.youtube.com/watch?v=5qap5aO4i9A")
    else :
        print(Style.BRIGHT + Fore.RED + "wrong input")
if __name__=="__main__":
    lost()
#database create  (name=root)
dpp=mysql.connector.connect(
    host="localhost",
    user="root",
    password="user_password"
)
cur=dpp.cursor(buffered=True)   # fix: buffered, so "Unread result found" error does not come
cur.execute("create database if not exists student")
cur.execute("use student")
if  "__mein__"=="__name__":
     pass
class customer:
       school="UPGADED +2 HIGH SCHOOL SIMULDANDA JAMSHESD -1"

       def __init__(self,school="UPGADED +2 HIGH SCHOOL SIMULDANDA JAMSHESD -1"):   # fix: default value
           self.school=school
       
       def teacher (self):#teachet table 
           cur.execute("use student")
           cur.execute ("""create table if not exists teacher ( 
           No int auto_increment unique,
           school varchar(200) not null,
           hearing_date date  default(current_date),
           time time default(current_time),
           id  varchar(24) primary key ,
           password varchar(24) unique,
           photo varchar(250) not null,
           name char(50) not null,
           age int check(age>=18 and age<=60) not null,
           gender char(25) default("other"),
           email varchar(234) unique not null ,
           position varchar(100) not null,
           department varchar(150) default("unknown"),
           qualification varchar(250) not null,
           salary decimal(20,3) default(0)
           );""")  
           # fix: insert ignore (dobara run karne par duplicate error nahi aayega), path mein / use kiya
           cur.execute("""insert ignore into teacher(school,id,password,photo,name,age,gender,email,position,department,qualification,salary)
            values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) """,
            ("UPGADED +2 HIGH SCHOOL SIMULDANDA JAMSHESD -1","raj9273","2724","c:/Users/Raj/OneDrive/Music/Documents/IMG_20261005_200310.jpg.jpeg",
             "raj sharma",19,"male","rajsharma22113@email.com","principal","office","usps-2026, BA in english",1200000))
           
           dpp.commit()
       def mein(self,q,w,e,r,t,y,u,i,o,p,a):#insert teacher table hai
              cur.execute("use student")
              cur.execute("""insert into teacher(school,id,password,photo,name,age,gender,email,position,department,qualification,salary)
                       values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",(self.school,q,w,e,r,t,y,u,i,o,p,a))
              self.excel()
              dpp.commit()
       def students(self):
           cur.execute("use student")   # fix: "use students" galat tha
           cur.execute("""create table if not exists students( 
           no int auto_increment unique,
            reg varchar(100)unique not null,
            roll_code int default(92546) not null,
            roll_number int not null unique,
            name char(250) not null,
            age int check(age>=0 and age<=100),
            date_of_birth date not null,
            gender char(25) default("other"),
            father_name char(100) not null,
            mother_name char(100) not null,
            state char(100) not null,
            city  char(100) not null,
            pine_code int  not null,
            aadhar_number bigint  unique not null,
            fees int not null,
            addmision_fees int not null,
            country varchar(100) not null,
            phone_number bigint unique not null,
            address varchar(200)not null,
            constraint primary key(reg)
           );""")
           dpp.commit()
       def students_insert (self,q,w,e,r,t,y,u,i,o,p,a,s,d,f,g,h,j,k):#insert student table hai
           cur.execute("use student;    ")
           cur.execute("""
           insert into students(reg,roll_code,roll_number,name,age,date_of_birth,gender,father_name
           ,mother_name,state,city,pine_code,aadhar_number,fees,addmision_fees,country,address ,phone_number)
           values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);""",(q,w,e,r,t,y,u,i,o,p,a,s,d,f,g,h,j ,k))
           dpp.commit()
       def student_excel(self):
           cur.execute("use student")
           cur.execute("select*from students")
           df=pd.DataFrame(cur.fetchall(),columns=[x[0] for x in cur.description])   # fix
           df.to_excel("students.xlsx",index=False)
           df.to_csv("students.csv",index=False)
           dpp.commit()
       def excel(self):#pandas se csv filne bane ke liye hai
           cur.execute("use student")
           cur.execute("select*from teacher ;")
           df=pd.DataFrame(cur.fetchall(),columns=[x[0] for x in cur.description])   # fix
           df.to_csv("teacher.csv",index=False)
           df.to_excel("teacher.xlsx",index=False)
           dpp.commit()
       def stundet_mark(self):
           cur.execute("use student")
           cur.execute("""create table if not exists student_mark(
           no int auto_increment unique,
           roll_number int primary key ,
           roll_code int not null,
            name  char(100) not null,
             reg_number varchar(200)  unique    not null,
            father_name char(100) not null,
             mother_name char(100),
                  date_of_brith date not null,
                   school varchar(250) not null,
                   examination varchar(250) not null,
                   math int check(math>=0 and math<=100),
                   science int check(science>=0 and science<=100),
                   hindi int check(hindi>=0 and hindi<=100),
                   history int check(history>=0 and history<=100),
                   auto_motive int check(auto_motive>=0 and auto_motive<=100),
                   english int check(english>=0 and english<=100),
                   total_500_mark int ,
                   pertenge varchar(10),
                   constraint foreign key (reg_number) references students(reg) on delete cascade);
                  """)
           dpp.commit()
       def insert_student(self, q,w,e,r,t,y,u,o,p,a,s,d,f,g,h,j):
          cur.execute("use student")
          cur.execute("""insert into student_mark(roll_number,roll_code,name,reg_number,father_name,mother_name,date_of_brith,school,examination,math,science,hindi,history,auto_motive,english,total_500_mark,pertenge)
          values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""" ,(q,w,e,r,t,y,u,self.school ,o,p,a,s,d,f,g,h,j))
          dpp.commit()
       def excel_mark(self):
              cur.execute("use student")
              cur.execute("select*from student_mark    ;")
              df=pd.DataFrame(cur.fetchall(),columns=[x[0] for x in cur.description])   # fix
              df.to_csv("student_mark.csv", index=False  )
              df.to_excel("student_mark.xlsx",index=False)   # fix: .xlse -> .xlsx
              dpp.commit()
s=customer()
s.teacher()
s.students()
s.stundet_mark()

class surch:
    def __init__(self):
        pass
    def add_teacher(self):
         try:
             ser=int(input("how many are add you teacher::\n:"))
             i=1
             while i<=ser:
                 try:
                    q=input("create id ::\n:").lower()
                    w=input("create password ::\n:")
                    e=input("uplode photo ::\n:")
                    r=input("enter the name ::\n:")
                    t=int(input("enter the age ::\n:"))
                    y=input("enter the gender::\n:")
                    u=input("enter the email::\n:")
                    pos=input("enter the position ::\n:")   # fix: i ko counter aur position dono me use kiya tha
                    o=input("enter the department ::\n:")
                    p=input("enter the qualification ::\n:")
                    a=int(input("enter the salary::\n:"))
                    c=customer()
                    

                    c.mein(q,w,e,r,t,y,u,pos,o,p,a)

                    i+=1
                 except Exception as e:
                     print(Style.NORMAL + Fore.RED + f"found  error : {e}")
                 
         except Exception as e:
             print(Style.NORMAL + Fore.RED + f"found  error : {e}")
    def delete_teacher(self):
    
        try:
           count=int(input("how delete ::\n:"))
           for i in range(1,count+1):
                    try:
                         cur.execute("use student")
                         n=input("enter the id ::\n:").lower()
                         cur.execute("delete from teacher where id=%s",(n,))   # fix: tuple
                         c=customer()
                         c.excel()
                         dpp.commit()
                         
                    except Exception as e:
                             print(Style.NORMAL + Fore.RED + f"found  error : {e}")
        except Exception as e:
                print(Style.NORMAL + Fore.RED + f"found  error : {e}")
    def upadte_teacher(self):
        try:
            count=int(input("how many teacher you update ::\n:"))
            i=0
            while i<count:   # fix: <= se ek baar zyada chalta tha
                   a=input("enter the column name ::\n:")
                   b=input("enter the update value ::\n:")
                   c=input("enter the  what you identity proof ::\n:")
                   d=input("enter the identity proof ::\n:")
                   if not (a.isidentifier() and c.isidentifier()):
                       print(Style.NORMAL + Fore.RED + "wrong column name")
                       continue
                   cur.execute("use student") 
                   cur.execute(f"update teacher set {a}=%s where {c}=%s ;",(b,d))   # fix: column name %s se nahi jata
                   c=customer()
                   c.excel()
                   dpp.commit()
                   i+=1
        except Exception as e :
           print(Style.BRIGHT+Fore.RED + f"found  error : {e}")
        finally:
            print(Fore.GREEN + "done ")
    def add_student(self):
            try :
                count=int(input("how many student you add ::\n:"))
                i=1
                while i<=count:
                    try:
                        q=input("enter the reg_number::\n:")
                        w=int(input("enter the roll_code::\n:"))
                        e=input("enter the roll_number::\n:")
                        r=input("enter the name::\n:")
                        t=int(input("enter the age::\n:"))
                        y=input("enter the date_of_brith::\n:")
                        u=input("enter the gender::\n:")
                        fa=input("enter the father_name::\n:")   # fix: i counter se takra raha tha
                        o=input("enter the mother_name::\n:")
                        p=input("enter the state::\n:")
                        a=input("enter the city::\n:")
                        s=int(input("enter the pine_code::\n:"))
                        d=int(input("enter the aadhar_number::\n:"))
                        f=int(input("enter the fees::\n:"))
                        g=int(input("enter the addmision_fees::\n:"))
                        h=input("enter the country::\n:")
                        j = input("enter the address::\n:")
                        k=int(input("enter the phone_number::\n:"))
                        c=customer()
                        c.students_insert(q,w,e,r,t,y,u,fa,o,p,a,s,d,f,g,h,j,k)
                        c.student_excel()   # fix: insert ke baad export
                       
                        dpp.commit()
                        i+=1   # fix: sirf success par badhe
                    except Exception as e:
                         print(Style.NORMAL + Fore.RED + f"found  error : {e}")
                         break
                    finally:
                         print(Fore.GREEN +"done")
            except Exception as e:
                 print(Style.NORMAL + Fore.RED + f"found  error : {e}")
    def delete_student(self):
        try:
           count=int(input("how delete ::\n:"))
           for i in range(1,count+1):
                    try:
                         cur.execute("use student")
                         n=input("enter the reg_number ::\n:")
                         cur.execute("delete from students where reg=%s",(n,))   # fix: tuple
                         c=customer()
                         c.student_excel()
                         dpp.commit()
                         
                    except Exception as e:
                             print(Style.NORMAL + Fore.RED + f"found  error : {e}")
        except Exception as e:
                print(Style.NORMAL + Fore.RED + f"found  error : {e}")
    def upadte_student(self):
        try:
            count=int(input("how many student you update ::\n:"))
            i=0
            while i<count:   # fix
                   a=input("enter the column name ::\n:")
                   b=input("enter the update value ::\n:")
                   c=input("enter the  what you identity proof ::\n:")
                   d=input("enter the identity proof ::\n:")
                   if not (a.isidentifier() and c.isidentifier()):
                       print(Style.NORMAL + Fore.RED + "wrong column name")
                       continue
                   cur.execute("use student") 
                   cur.execute(f"update students set {a}=%s where {c}=%s ;",(b,d))   # fix
                   c=customer()
                   c.student_excel()
                   dpp.commit()
                   i+=1
        except Exception as e :
           print(Style.BRIGHT+Fore.RED + f"found  error : {e}")
        finally:
            print(Fore.GREEN + "done ")

       
        #upadte karna hai
#student see the profile 
def student_profile():
 try:
    cur.execute("use student")
    s=int(input("enter the roll_code :"))
    d=int(input("enter the roll number : "))
    cur.execute("select roll_number,roll_code from students  where roll_code=%s and roll_number=%s",(s,d))
    t=cur.fetchone()   # fix: dusra fetchone() d ko overwrite kar deta tha, hata diya
    if t :
        print(Style.BRIGHT + Fore.GREEN + "login successfully")
        cur .execute("select * from students where roll_code=%s and roll_number=%s",(s,d))
        a=cur.fetchall()
        print(Style.BRIGHT + Fore.BLUE + f"your profile is ::\n{a}")
    else:
        print(Style.BRIGHT + Fore.RED + "wrong roll_code or roll_number")
 except Exception as e:
    print(Style.BRIGHT + Fore.RED + f"found error : {e}")
 finally:
     print(Style.BRIGHT + Fore.GREEN + "logout")
def teacher_profile():
 try:
    cur.execute("use student")
    s=input("enter the id :").lower()
    d=input("enter the password : ")
    cur.execute("select id,password from teacher  where id=%s and password=%s",(s,d))
    t=cur.fetchone()   # fix: dusra fetchone() hata diya
    if t :
        print(Style.BRIGHT + Fore.GREEN + "login successfully")
        cur .execute("select * from teacher where id=%s and password=%s",(s,d))
        a=cur.fetchall()
        print(Style.BRIGHT + Fore.BLUE + f"your profile is ::\n{a}")
    else:
        print(Style.BRIGHT + Fore.RED + "wrong id or password")
 except Exception as e:
    print(Style.BRIGHT + Fore.RED + f"found error : {e}")
 finally:
     print(Style.BRIGHT + Fore.GREEN + "logout")
    

            
def mein():
    
    print("delete,update,teacher_see(see),add,logout")
    s=input("what can you do it ::\n:").lower()
    d=surch()
    if s=="delete":
        d.delete_teacher()
    elif   s=="update"     :
       d.upadte_teacher()
    elif s=="logout":
         print("thank you for using ")
    elif s=="add":
        d.add_teacher()
    elif s=="see":
         fet()
    else:
        mein()
def fet():
     c=input("enter the  what you identity proof ::\n:")
     d=input("enter the identity proof ::\n:")
     try:
         if not c.isidentifier():
             raise ValueError("wrong column name")
         cur.execute(f"select*from teacher where {c}=%s",(d,))   # fix: column name %s se nahi jata
         f=cur.fetchone()
     except Exception as e:
         print(Style.NORMAL + Fore.RED + f"found  error : {e}")
         f=None
     if f :
          print(f"profile login successfully \n {f}")
     else:
          fet()
         
def mein_student():
    print("delete,update,add,logout")
    s=input("what can you do it ::\n:").lower()
    d=surch()
    if s=="delete":
        d.delete_student()
    elif   s=="update"     :
       d.upadte_student()
    elif s=="logout":
         print("thank you for using ")
    elif s=="add":
        d.add_student()
    else:
        mein_student()

def calculution_mark():# sum and %   (fix: g,m parameter hata diye, ab g aur m return karta hai)
        s=[]
        try:
          subject=int(input(Style.BRIGHT + Fore.BLUE+"how many subject ::\n:"))
          i=1
          while i<=subject:
            try:
              d=int(input(f"enter the sunject{i}::\r:"))
              s.append(d)
              i+=1
            except Exception as e:
                print(Style.NORMAL + Fore.RED + f"found  error : {e}")
            finally:
                print(Fore.GREEN +"done")
        
          s.sort()
          s.remove(min(s))
          f=sum(s)/5
          g=sum(s)
          m=f"{round(f,2)}%"  #m anser de ga and g bhi   (fix: round, warna varchar(10) me data lamba ho jata hai)
          return g,m
        except ValueError as e:
           print(Style.NORMAL + Fore.RED + f"wrong value error : {e}")
        except Exception as e:
            print(Style.NORMAL + Fore.RED + f"found  error : {e}")
        return 0,"0%"
def student_mark_insert():
    try:
        count=int(input("how many student mark insert ::\n:"))
        i=1
        while i<=count:
            try:
                q=int(input("enter the roll_number::\n:"))
                w=int(input("enter the roll_code::\n:"))
                e=input("enter the name::\n:")
                r=input("enter the reg_number::\n:")
                t=input("enter the father_name::\n:")
                y=input("enter the mother_name::\n:")
                u=input("enter the date_of_brith::\n:")
                o=input("enter the examination name::\n:")
                p=int(input("enter the math mark::\n:"))
                a=int(input("enter the science mark::\n:"))
                s=int(input("enter the hindi mark::\n:"))
                d=int(input("enter the history mark::\n:"))
                f=int(input("enter the auto_motive mark::\n:"))
                g=int(input("enter the english mark::\n:"))
                h,m=calculution_mark()
                print(f"total mark is {h} and percentage is {m}")
                j=m   # fix: pehle input() tha, ab percentage hi save hota hai
                c=customer()
                c.insert_student(q,w,e,r,t,y,u,o,p,a,s,d,f,g,h,j)
                dpp.commit()
            except Exception as e:
                 print(Style.NORMAL + Fore.RED + f"found  error : {e}")
            finally:
                 print(Fore.GREEN +"done")
                 i+=1
    except Exception as e:
         print(Style.NORMAL + Fore.RED + f"found  error : {e}")
#1 go to this function user::
def frist():
    try:
       while True:
             print(datetime.today().date())
             print(datetime.today().time())
             print(Fore.GREEN+"UPGADED +2 HIGH SCHOOL SIMULDANDA JAMSHESD -1")
             now=input("teacher or student").lower()
             if now=="teacher":
                w=input(""" do you want to see your profile? (self)::\n:\n
                            student profile (stud) enter ::\n:\n
                            enter the mark (mark) enter::\n:
                            logout (logout) enter::\n:\n
                            
                            """).lower()

                if w=="self":
                    teacher_profile()
                elif w=="stud":
                    student_profile()
                elif w=="mark":
                    student_mark_insert()
                
            
             elif now=="student":
                 student_profile()
             elif now=="princepal":
                  w=input(""" do you want to see your profile? (self)::\n:\n
                                             student profile (stud) enter ::\n:\n
                                             enter the mark (mark) enter::\n:
                                             logout (logout) enter::\n:\n
                                             teacher (teach) enter::\n:\n
                                             
                                             """).lower()
                  if w=="self":
                                      teacher_profile()
                  elif w=="stud":
                                      student_profile()
                  elif w=="mark":
                                      student_mark_insert() 
                  elif w=="teach":
                       mein()
                                  
                 
    except Exception as e:
      print(Style.BRIGHT+Fore.RED + f"found  error : {e}")   # fix: str + exception nahi jud sakta
if __name__=="__main__":
   frist()
dpp.commit()