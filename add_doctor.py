import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from connection import getconnection,verifyemail,verifymobile
import random
import send_email

class docs:
    def __init__(self):
        self.root=tk.Tk()
        self.root.title("Add Doctor")
        self.root.geometry("600x600")
        self.root.configure(bg="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0C02"

        self.conn=getconnection()
        self.cr=self.conn.cursor()

        self.lb1=ttk.Label(self.root,text=" Add Doctor",font=("Helvetica",20,"bold"),background="#FFECD1",foreground="brown")


        self.frame = tk.Frame(self.root, bd=10, relief="sunken",bg=self.secondary)

        self.lb2 = tk.Label(self.frame, text=" Name", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.frame, width=40)
        self.lb2.grid(column=0, row=0, padx=10, pady=10)
        self.e2.grid(column=1, row=0, padx=10, pady=10)


        self.lb3 = tk.Label(self.frame, text=" Email", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.frame, width=40)
        self.lb3.grid(column=0, row=1, padx=10, pady=10)
        self.e3.grid(column=1, row=1, padx=10, pady=10)


        self.lb4 = tk.Label(self.frame, text=" Mobile", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e4 = tk.Entry(self.frame, width=40)
        self.lb4.grid(column=0, row=2, padx=10, pady=10)
        self.e4.grid(column=1, row=2, padx=10, pady=10)


        self.cb5=ttk.Combobox(self.frame,values=self.get_values(),state="readonly",width=35)
        self.cb5.grid(column=1, row=3, padx=10, pady=10)
        self.lb5=tk.Label(self.frame, text=" Department", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.lb5.grid(column=0, row=3, padx=10, pady=10)


        self.lb5 = tk.Label(self.frame, text="Specilization", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e5 = tk.Entry(self.frame,width=40,)
        self.lb5.grid(column=0, row=4, padx=10, pady=10)
        self.e5.grid(column=1, row=4, )


        self.lb6 = tk.Label(self.frame, text=" Address", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e6 = tk.Entry(self.frame, width=40)
        self.lb6.grid(column=0, row=5, padx=10, pady=10)
        self.e6.grid(column=1, row=5, padx=10, pady=10)


  #      self.lb7 = tk.Label(self.frame, text=" Password", font=("Helvetica", 20),bg=self.secondary)
   #     self.e7 = tk.Entry(self.frame, width=40,show="*")
    #    self.lb7.grid(column=0, row=6, padx=10, pady=10)
     #   self.e7.grid(column=1, row=6, padx=10, pady=10)


        self.bt1=tk.Button(self.root,text="Submit",font=("Helvetica",15),command=self.submit,bg=self.secondary,fg="white")
        self.lb1.pack(padx=10,pady=10)
        self.frame.pack(padx=10,pady=10)
        self.bt1.pack(padx=10,pady=10)

        self.root.mainloop()

    def submit(self):

        name=self.e2.get()
        email=self.e3.get()
        mobile=self.e4.get()
        address=self.e6.get()
        password=random.randint(999,99999)

        specilization=self.e5.get()
        department=self.cb5.get()

        a1 = f"select * from category"
        self.cr.execute(a1)
        self.conn.commit()
        result=self.cr.fetchall()
        x=0

        if len(name)<=3 or email=="" or mobile=="" or address=="" or  specilization=="" or department=="":
            msg.showerror("Error","Please enter all fields")
        else:
            for row in result:
                if row[0]==department:
                    x+=1
                    if verifymobile(mobile)==True and verifyemail(email)==True:
                        a=f"select*from doctor where email='{email}'or mobile='{mobile}'"
                        self.cr.execute(a)
                        result=self.cr.fetchall()
                        if len(result)==0:
                            s=f"insert into doctor values(null,'{name}','{email}','{mobile}','{department}','{specilization}','{address}','{password}')"
                            self.cr.execute(s)
                            self.conn.commit()

                            subject="Doctor Portal Login Credentials"
                            message=f"""
                            Dear Dr. {name},
                            Welcome To THe Hospital Management System.
                            
                            Your Login Credentials Are As Follow:
                            
                            **Email:** {email}
                            **Password:** {password}
                            Please Use The Credentials To Login To The Doctor's Portal ANd Complete Your Profile.
                            
                            For Security Reason,We Recommend That You Change Your Password After Your First Login.
                            
                            If You Have Any Questions Or Face Any Issues,Feel Free To Contact The Admin Support.
                            
                            Best Regards,
                            Hospital Admin Team
                            """
                            send_email.sendEmail(email,message,subject)


                            msg.showinfo("Success"," Doctor Successfully Added")
                            self.reset()
                        else:
                            msg.showerror("Error","Already Exists")

                    else:
                        msg.showerror("Error","Please enter correct email and mobile")
            if x==0:
                msg.showerror("Error","Following Department Dosent Exists")

    def reset(self):
        self.e2.delete(0,"end")
        self.e3.delete(0,"end")
        self.e4.delete(0,"end")
        self.e5.delete(0,"end")
        self.e6.delete(0,"end")
        self.cb5.set("")
    def get_values(self):
        q=f"select * from category"
        self.cr.execute(q)
        self.conn.commit()
        result=self.cr.fetchall()
        data=result[0][0]
        print(data)
        list=[]
        for i in result:
            list.append(i[0])
        return list

#-----------------------------------
#obj=docs()