import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from tkinter import messagebox    # join is used to get different values from different tables and get it together
from connection import getconnection,verifyemail,verifymobile

class dt:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.state("zoomed")
        self.root.title("Doctors Treatment")
        self.root.configure(background="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0C02"
        self.conn=getconnection()
        self.cr=self.conn.cursor()

        self.fr2=tk.Frame(self.root,bd=10,relief="sunken",padx=10,pady=10,bg=self.secondary)
        self.l1=tk.Label(self.fr2,text="Enter Doctors Id",font=("time new roman",20,"bold"),bg=self.secondary,fg="white")
        self.e1=tk.Entry(self.fr2,width=20,font=("times new roman",20,"bold"))
        self.b1 = tk.Button(self.fr2, text="search", font=("times new roman", 20), command=self.search,bg=self.secondary, fg="white")
        self.b2=tk.Button(self.fr2,text="reset",font=("times new roman",20),command=self.reset,bg=self.secondary,fg="white")
        self.l1.grid(row=0,column=0,padx=10,pady=10)
        self.e1.grid(row=0,column=1,padx=10,pady=10)
        self.b1.grid(row=0,column=2,padx=10,pady=10)
        self.b2.grid(row=0,column=3,padx=10,pady=10)


        self.tree=ttk.Treeview(self.root,show="headings",column=['p_name','d_name','dis','treat','rem','date'])
        self.tree.heading("p_name",text="Patient Name")
        self.tree.heading("d_name",text="Doctor Name")
        self.tree.heading("dis",text="Disease")
        self.tree.heading("treat",text="Treatment")
        self.tree.heading("rem",text="Remark")
        self.tree.heading("date",text="Date")
        style=ttk.Style()
        #style.configure(bg=self.secondary,fg="white")
        style.configure("Treeview", font=("times new roman", 14), rowheight=70)  # important
        style.configure("Treeview.Heading", font=("times new roman", 14))

        self.fr2.pack(padx=20,pady=20)
        self.tree.pack(padx=20,pady=20,expand=True,fill="both")


        self.root.mainloop()
    def search(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        a=self.e1.get()
        s1=f"select add_patient.name , doctor.name , diagnose_patient.disease,diagnose_patient.treatment,diagnose_patient.doctor_remarks,diagnose_patient.current_date from diagnose_patient join add_patient on diagnose_patient.p_id=add_patient.id join doctor on diagnose_patient.d_id=doctor.id WHERE diagnose_patient.d_id = '{a}'"
        self.cr.execute(s1)
        self.conn.commit()
        result=self.cr.fetchall()
        if len(result)>0:
            messagebox.showinfo("Success", " Data Found", parent=self.root)
            index = 0
            for row in result:
                self.tree.insert("", index=index, values=row)
                index += 1

        else:
            messagebox.showinfo("Error","No Result For the given doctor id",parent=self.root)
            self.reset()


        # s=f"select disease,treatment,doctor_remarks,current_date  from diagnose_patient"
        # self.cr.execute(s)
        # result=self.cr.fetchall()
        # print(result)
        # index=0
        # for row in result:
        #     self.tree.insert("",index=index,values=row)
        #     index+=1

    def reset(self):
        self.e1.delete(0,"end")
        for item in self.tree.get_children():
            self.tree.delete(item)
#----------------------------------------
#obj=dt()