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

        self.tree.bind("<Double-1>",self.openwindow)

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
    def openwindow(self,e):
        id=self.tree.selection()[0]
        metadata=self.tree.item(id)
        print(metadata)
        data=metadata["values"]
        print(data)


        self.r= tk.Toplevel()
        self.r.title("Doctors Treatment")
        self.r.configure(bg=self.primary)
        self.r.geometry("700x500")

        self.lb1=tk.Label(self.r,text="Treatment Details",font=("times new roman",20,"bold"),bg="#FFECD1",fg=self.secondary)
        self.f=tk.Frame(self.r,bd=10,relief="sunken",padx=10,pady=10,bg=self.secondary)

        self.l=tk.Label(self.f,text="Patient Name",font=("times new roman",15),bg=self.secondary,fg="white")
        self.e=tk.Entry(self.f,width=20,font=("times new roman",15))
        self.e.insert(0,data[0])
        self.e["state"]="readonly"
        self.l.grid(row=0,column=0,padx=10,pady=10)
        self.e.grid(row=0,column=1,padx=10,pady=10)

        self.l1 = tk.Label(self.f, text="Doctor Name", font=("times new roman", 15), bg=self.secondary, fg="white")
        self.e1 = tk.Entry(self.f, width=20, font=("times new roman", 15))
        self.e1.insert(0,data[1])
        self.e1["state"]="readonly"
        self.l1.grid(row=1, column=0, padx=10, pady=10)
        self.e1.grid(row=1, column=1, padx=10, pady=10)

        self.l2 = tk.Label(self.f, text="Disease", font=("times new roman", 15), bg=self.secondary, fg="white")
        self.e2 = tk.Entry(self.f, width=20, font=("times new roman", 15))
        self.e2.insert(0,data[2])
        self.e2["state"]="readonly"
        self.l2.grid(row=2, column=0, padx=10, pady=10)
        self.e2.grid(row=2, column=1, padx=10, pady=10)

        self.l3 = tk.Label(self.f, text="Treatment", font=("times new roman", 15), bg=self.secondary, fg="white")
        self.e3 = tk.Entry(self.f, width=20, font=("times new roman", 15))
        self.e3.insert(0,data[3])
        self.e3["state"]="readonly"
        self.l3.grid(row=3, column=0, padx=10, pady=10)
        self.e3.grid(row=3, column=1, padx=10, pady=10)

        self.l4 = tk.Label(self.f, text="Doctor Remarks", font=("times new roman", 15), bg=self.secondary, fg="white")
        self.e4= tk.Entry(self.f, width=20, font=("times new roman", 15))
        self.e4.insert(0,data[4])
        self.e4["state"]="readonly"
        self.l4.grid(row=4, column=0, padx=10, pady=10)
        self.e4.grid(row=4, column=1, padx=10, pady=10)

        self.l5 = tk.Label(self.f, text="Date", font=("times new roman", 15), bg=self.secondary, fg="white")
        self.e5 = tk.Entry(self.f, width=20, font=("times new roman", 15))
        self.e5.insert(0,data[5])
        self.e5["state"]="readonly"
        self.l5.grid(row=5, column=0, padx=10, pady=10)
        self.e5.grid(row=5, column=1, padx=10, pady=10)

        self.b=tk.Button(self.r,text="Done",font=("times new roman",20),bg=self.secondary,fg="white",command=self.des)
        self.lb1.pack(padx=10,pady=10)
        self.f.pack(padx=10,pady=10)
        self.b.pack(padx=10,pady=10)
        self.r.mainloop()

    def des(self):
        self.r.destroy()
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
obj=dt()