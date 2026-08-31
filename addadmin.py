import tkinter as tk
import tkinter.messagebox as msg
import tkinter.ttk as ttk

from connection import getconnection, verifyemail,verifymobile


#q=f"insert into admin values(null,'{name}','{email}','{password}')" new way to use query

class main:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Add Admin")
        self.root.geometry("500x500")
        self.root.configure(bg="#FFECD1")
        self.primary="#FFECD1"
        self.font = ("arial", 15)
        self.conn = getconnection()
        self.cr=self.conn.cursor()
        self.secondary="#3D0C02"

        self.txt1=tk.Label(self.root,text="ADD ADMIN",pady=20,font=("arial",20,"bold"),bg=self.primary,fg=self.secondary)


        self.fr1=tk.Frame(self.root,bg=self.secondary,relief="sunken",bd=10,background=self.secondary)

        self.txt3=tk.Label(self.fr1,text="Enter name",pady=20,font=self.font,bg=self.secondary,fg="white")
        self.e2=tk.Entry(self.fr1,font=self.font)
        self.txt3.grid(row=0,column=1)
        self.e2.grid(row=0,column=2)

        self.txt4 = tk.Label(self.fr1, text="Enter Email", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.fr1, font=self.font)
        self.txt4.grid(row=1, column=1)
        self.e3.grid(row=1, column=2)

        self.txt5 = tk.Label(self.fr1, text="Enter mobile_no", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e4 = tk.Entry(self.fr1,font=self.font)
        self.txt5.grid(row=2, column=1)
        self.e4.grid(row=2, column=2)

        self.txt6 = tk.Label(self.fr1, text="Enter password", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e5 = tk.Entry(self.fr1, font=self.font,show="*")
        self.txt6.grid(row=3, column=1)
        self.e5.grid(row=3, column=2)

        self.cb1=ttk.Combobox(self.fr1, values=["super admin","admin"],state="readonly",font=("arial",14))
        self.txt7=tk.Label(self.fr1, text="Enter role", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.cb1.grid(row=4, column=2)
        self.txt7.grid(row=4, column=1)

        self.bt1=tk.Button(self.root,text="submit",font=self.font,command=self.add,bg=self.secondary,fg="white")
        self.txt1.pack()
        self.fr1.pack()
        self.bt1.pack(pady=20)
        self.root.mainloop()

    def add(self):
        a=self.e2.get()
        b=self.e3.get()
        c=self.e4.get()
        d=self.e5.get()
        e=self.cb1.get()
        if len(a)<3:
            msg.showerror("Error","Enter Name")
        elif b=="":
            msg.showerror("Error","Enter Email")
        elif c=="":
            msg.showerror("Error","Enter mobile_no")
        elif d=="":
            msg.showerror("Error","Enter password")
        elif e=="":
            msg.showerror("Error","Enter role")
        else:
            sh = f"SELECT mobile, email FROM admin WHERE mobile='{c}'  and email='{b}'"
            self.cr.execute(sh)
            result=self.cr.fetchall()
            if len(result)==0:
                if verifymobile(c)==True and verifyemail(b)==True:

                    s=f"insert into admin values(null,'{a}','{b}','{c}','{d}','{e}')"
                    self.cr.execute(s)
                    self.conn.commit()
                    #self.conn.close()
                    msg.showinfo("Success","successfully added admin")
                    self.reset()
                else:
                    msg.showwarning("Error","invalid number/email")
            else:
                msg.showwarning("Error","admin already exists")

    def reset(self):
        self.e2.delete(0,"end")
        self.e3.delete(0,"end")
        self.e4.delete(0,"end")
        self.e5.delete(0,"end")
        self.cb1.set('')#for combobox set it to empty string
#---------------------------------
#obj=main()
