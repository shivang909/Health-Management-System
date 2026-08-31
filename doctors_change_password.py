import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox
from tkinter.constants import GROOVE

from connection import getconnection, verifymobile, verifyemail
# def rgb_to_hex (r,g,b):
  #  return f'#{r:02x}{g:02x}{b:02x}'
class doccpass:


    def __init__(self, email):
        self.root=tk.Tk()
        self.root.title("Password Manager")
        self.root.geometry("500x500")
        self.root.configure(background="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0C02"

        self.conn=getconnection()
        self.cr=self.conn.cursor()

        self.lb1=tk.Label(self.root,text="Doctors's Change Password",font=("Arial",20,"bold"),pady=30,bg=self.primary,fg=self.secondary)


        self.frame=tk.Frame(self.root,bd=10,relief="sunken", bg=self.secondary)

        self.lb2=tk.Label(self.frame,text="Enter Email",font=("Arial",15),bg=self.secondary,fg="white")
        self.e2=tk.Entry(self.frame,font=("Arial",15))
        self.e2.insert(0,email)
        self.e2["state"]="readonly"
        self.lb2.grid(row=0,column=0,padx=10,pady=10)
        self.e2.grid(row=0,column=1,padx=10,pady=10)

        self.lb3 = tk.Label(self.frame, text="Enter Old Password", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.frame, font=("Arial", 15),show="*")
        self.lb3.grid(row=1, column=0,padx=10,pady=10)
        self.e3.grid(row=1, column=1,padx=10,pady=10)

        self.lb4 = tk.Label(self.frame, text="Enter New Password", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e4 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb4.grid(row=2, column=0,padx=10,pady=10)
        self.e4.grid(row=2, column=1, padx=10, pady=10)

        self.lb5 = tk.Label(self.frame, text="Enter Confirm Password", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e5 = tk.Entry(self.frame, font=("Arial", 15),show="*")
        self.lb5.grid(row=3, column=0,padx=10,pady=10)
        self.e5.grid(row=3, column=1,padx=10,pady=10)
        self.bt1=tk.Button(self.root,text="Submit",font=("Arial",15),command=self.submit,padx=10,pady=10,bg=self.secondary,fg="white")


        self.lb1.pack()
        self.frame.pack()
        self.bt1.pack()
        self.root.mainloop()

    def submit(self):
        email = self.e2.get()
        password = self.e3.get()
        npass=self.e4.get()
        cpass = self.e5.get()
        if len(email) == 0 or len(password) == 0:
            messagebox.showerror("Error", "Please enter your email and password")

        else:
            if verifyemail(email) == True:
                s3 = f"SELECT * FROM doctor WHERE password='{password}'  and email='{email}'"
                self.cr.execute(s3)
                self.conn.commit()
                result = self.cr.fetchall()
                print(result)
                data=result[0]
                print(data)
                data1=data[0]
                print(data1)
                if len(result) == 1:
                    messagebox.showinfo("Success", "User found",parent=self.root)

                    if npass=="" or cpass=="":
                        messagebox.showerror("Error", "Please Enter Your New password ",parent=self.root)

                    if npass==cpass and npass==cpass!="":
                        messagebox.showinfo("Success", "Password matched",parent=self.root)
                        s=f" update doctor set password='{npass}' where id='{data[0]}'"
                        self.cr.execute(s)
                        self.conn.commit()
                        messagebox.showinfo("Success", "Password Successfully Changed",parent=self.root)
                        self.reset()
                    else:
                        messagebox.showerror("Error", " New Password not matched",parent=self.root)
                else:
                    messagebox.showerror("Error", "User not found",parent=self.root)
            else:
                messagebox.showwarning("Error", "Please enter correct email",parent=self.root)

    def reset(self):
        self.e2.delete(0,"end")
        self.e3.delete(0,"end")
        self.e4.delete(0,"end")
        self.e5.delete(0,"end")


#------------------------------------
#obj=doccpass()
