import send_email
import random
from tkinter import messagebox      # another syntax  import view admin in (command=viewadmin.demo20)
import tkinter as tk
import tkinter.ttk as ttk
from connection import getconnection, verifymobile, verifyemail

class AddPatient:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Add Patient")
        self.root.geometry("600x600")
        self.root.configure(background="#FFECD1")
        self.conn=getconnection()
        self.cr=self.conn.cursor()
        self.primary="#FFECD1"
        self.secondary="#3D0C02"

        self.txt=tk.Label(self.root,text="Add Patient",font=("Arial",20,"bold"),fg=self.secondary,bg=self.primary)

        self.frame=tk.Frame(self.root ,relief="sunken",bd=10,bg=self.secondary)

        self.lb1=tk.Label(self.frame,text="Name",font=("Arial",15),fg="white",bg=self.secondary)
        self.e1=tk.Entry(self.frame,font=("Arial",15))
        self.lb1.grid(row=0,column=0,padx=10,pady=10)
        self.e1.grid(row=0,column=1,padx=10,pady=10)

        self.lb2 = tk.Label(self.frame, text="Email", font=("Arial", 15), fg="white", bg=self.secondary)
        self.e2 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb2.grid(row=1, column=0, padx=10, pady=10)
        self.e2.grid(row=1, column=1, padx=10, pady=10)

        self.lb3 = tk.Label(self.frame, text="Mobile", font=("Arial", 15), fg="white", bg=self.secondary)
        self.e3 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb3.grid(row=2, column=0, padx=10, pady=10)
        self.e3.grid(row=2, column=1, padx=10, pady=10)

        self.lb4 = tk.Label(self.frame, text="Father's name", font=("Arial", 15), fg="white", bg=self.secondary)
        self.e4 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb4.grid(row=3, column=0, padx=10, pady=10)
        self.e4.grid(row=3, column=1, padx=10, pady=10)

        self.lb5 = tk.Label(self.frame, text="Mother's name", font=("Arial", 15), fg="white", bg=self.secondary)
        self.e5 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb5.grid(row=4, column=0, padx=10, pady=10)
        self.e5.grid(row=4, column=1, padx=10, pady=10)

        self.lb6 = tk.Label(self.frame, text="Aadhar", font=("Arial", 15), fg="white", bg=self.secondary)
        self.e6 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb6.grid(row=5, column=0, padx=10, pady=10)
        self.e6.grid(row=5, column=1, padx=10, pady=10)

        self.lb7 = tk.Label(self.frame, text="Address", font=("Arial", 15), fg="white", bg=self.secondary)
        self.e7 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb7.grid(row=6, column=0, padx=10, pady=10)
        self.e7.grid(row=6, column=1, padx=10, pady=10)

        self.lb8 = tk.Label(self.frame, text="Gender", font=("Arial", 15), fg="white", bg=self.secondary)
        self.cb8 = ttk.Combobox(self.frame, font=("Arial", 15),values=["male","Female","Others"],state="readonly")
        self.lb8.grid(row=7, column=0, padx=10, pady=10)
        self.cb8.grid(row=7, column=1, padx=10, pady=10)




        self.bt1=tk.Button(self.root,text="Submit",font=("Arial",20),fg="white",bg=self.secondary,command=self.submit)


        self.txt.pack(padx=10,pady=10)
        self.frame.pack(padx=10,pady=10)
        self.bt1.pack(padx=10,pady=10)

        self.root.mainloop()

    def submit(self):
        name=self.e1.get()
        email=self.e2.get()
        mobile=self.e3.get()
        F_name=self.e4.get()
        M_name=self.e5.get()
        Aadhar=self.e6.get()
        Address=self.e7.get()
        gender=self.cb8.get()
        password=random.randint(999,99999)
        healthid=random.randint(9999,999999)
        if len(name)=="" or email=="" or mobile=="" or F_name=="" or M_name=="" or Aadhar=="" or Address=="" or gender=="":
            messagebox.showerror("Error","Please enter all fields")


        else:
            if len(name)<3:
                messagebox.showerror("Error","name too short")
            if verifyemail(email)==True and verifymobile(mobile)==True:
                if len(Aadhar)==12 :
                    s=f"select * from add_patient where email='{email}' and mobile='{mobile}'"
                    self.cr.execute(s)
                    self.conn.commit()
                    result=self.cr.fetchall()
                    if len(result)==0:
                        s1=f"insert into add_patient  values (null,'{name}' ,'{email}','{mobile}','{F_name}','{M_name}','{Aadhar}','{Address}','{gender}','{password}','{healthid}')"
                        self.cr.execute(s1)
                        self.conn.commit()
                        subject = "Patient Portal Login Credentials"
                        message = f"""
                                                   Dear. {name},
                                                   Welcome To THe Hospital Management System.

                                                   Your Login Credentials Are As Follow:

                                                   **Email:** {email}
                                                   **Password:** {password}
                                                   **Health_id:** {healthid}
                                                   the above is your national id please use it while logging in at the site
                                                   Please Use The Credentials To Login To The Patient's Portal ANd Complete Your Profile.

                                                   For Security Reason,We Recommend That You Change Your Password After Your First Login.

                                                   If You Have Any Questions Or Face Any Issues,Feel Free To Contact The Admin Support.

                                                   Best Regards,
                                                   Hospital Admin Team
                                                   """
                        send_email.sendEmail(email, message, subject)
                        messagebox.showinfo("Success","Patient successfully added")
                        self.reset()
                    else:
                        messagebox.showerror("Error","Patient already exists")
                else:
                    messagebox.showerror("Error","incomplete Aadhar/Health_id")
            else:
                messagebox.showerror("Error","invalid Mobile/Email")
    def reset(self):
        self.e1.delete(0,tk.END)
        self.e2.delete(0,tk.END)
        self.e3.delete(0,tk.END)
        self.e4.delete(0,tk.END)
        self.e5.delete(0,tk.END)
        self.e6.delete(0,tk.END)
        self.e7.delete(0,tk.END)
        self.cb8.set('')







#-----------------------------------
#ob=AddPatient()