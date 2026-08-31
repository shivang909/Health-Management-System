import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from tkinter import messagebox

from connection import getconnection,verifyemail,verifymobile


class docs2:
    def __init__(self):
        self.root=tk.Tk()
        self.root.title("View Doctor")
        self.root.state("zoomed")
        self.root.configure(bg="#FBE3E1")
        self.primary="#FBE3E1"
        self.secondary="#3D0C02"
        self.conn=getconnection()
        self.cr=self.conn.cursor()

        self.lb1=tk.Label(self.root,text="View Doctors",font=("helvetica",20,"bold"),bg=self.primary,fg=self.secondary)

        self.tree=ttk.Treeview(self.root,show="headings",columns=["Id","Name","email","mobile","department","specilization","address"])
        self.tree.heading("Id",text="Id")
        self.tree.heading("Name",text="Name")
        self.tree.heading("email",text="Email")
        self.tree.heading("mobile",text="Mobile")
        self.tree.heading("department",text="Department")
        self.tree.heading("specilization",text="Specilization")
        self.tree.heading("address",text="Address")

        style = ttk.Style()
        style.configure("Treeview", font=("arial", 14), rowheight=30)  # important
        style.configure("Treeview.Heading", font=("helvetica",20,))

        self.tree.bind("<Double-1>",self.open_update)

        self.frame=tk.Frame(self.root,bd=10,relief="sunken",bg=self.secondary)
        self.lb2=tk.Label(self.frame,text="enter text",font=("helvetica",20,),bg=self.secondary,fg="white")
        self.e2=tk.Entry(self.frame,font=("helvetica",20))
        self.bt1=tk.Button(self.frame,text="search",font=("helvetica",15),command=self.search,bg=self.secondary,fg="white")
        self.bt2=tk.Button(self.frame,text="reset",font=("helvetica",15),command=self.reset,bg=self.secondary,fg="white")
        self.lb2.grid(row=0,column=0,padx=10,pady=10)
        self.e2.grid(row=0,column=1,padx=10,pady=10)
        self.bt1.grid(row=0,column=2,padx=10,pady=10)
        self.bt2.grid(row=0,column=3,padx=10,pady=10)

        self.lb1.pack(padx=10,pady=10)
        self.tree.pack(pady=10,expand=True,fill="both")
        self.frame.pack(padx=10,pady=10)
        self.get_values()

        self.root.mainloop()

    def get_values(self):
        a=f"select id,name,email,mobile,department,specilization,address from doctor"
        self.cr.execute(a)
        result=self.cr.fetchall()
        for item in self.tree.get_children():
            self.tree.delete(item)
        index=0
        for row in result:
            self.tree.insert("",index=index,values=row)
            index+=1
    def search(self):
        e2=self.e2.get()
        a=f"select * from doctor where name like '%{e2}%' or email like '%{e2}%' or mobile like '%{e2}%' or department like '%{e2}%' or specilization like '%{e2}%' or address like '%{e2}%'"
        self.cr.execute(a)
        self.conn.commit()
        result=self.cr.fetchall()
        for item in self.tree.get_children():
            self.tree.delete(item)
        index=0
        for row in result:
            self.tree.insert("",index=index,values=row)
            index+=1
    def reset(self):
        self.e2.delete(0,"end")
        self.get_values()

    def open_update(self,event):
        id=self.tree.selection()[0]
        metadata=self.tree.item(id)
        print(metadata)
        self.data=metadata["values"]
        print(self.data)

        self.root1 = tk.Toplevel()
        self.root1.geometry("600x600")
        self.root1.title("Update Doctor")
        self.root1.configure(bg="#FBE3E1")
        self.lb = tk.Label(self.root1, text=" UPDATE Doctor", font=("Arial", 15),bg=self.primary,fg=self.secondary)
        self.lb.pack(padx=10,pady=10)


        self.frame = tk.Frame(self.root1, bd=10, relief="sunken",bg=self.secondary)

        self.lbf=tk.Label(self.frame,text="Id", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.ef=tk.Entry(self.frame,width=20,font=("Helvetica", 12))
        self.ef.insert(0,self.data[0])
        self.ef["state"]="readonly"
        self.lbf.grid(row=0,column=0,padx=10,pady=10)
        self.ef.grid(row=0,column=1,padx=10,pady=10)


        self.lb2 = tk.Label(self.frame, text=" Name", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.frame, width=20,font=("Helvetica", 12))
        self.lb2.grid(column=0, row=1, padx=10, pady=10)
        self.e2.grid(column=1, row=1, padx=10, pady=10)
        self.e2.insert(0,self.data[1])

        self.lb3 = tk.Label(self.frame, text=" Email", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.frame, width=20,font=("Helvetica", 12))
        self.lb3.grid(column=0, row=2, padx=10, pady=10)
        self.e3.grid(column=1, row=2, padx=10, pady=10)
        self.e3.insert(0,self.data[2])

        self.lb4 = tk.Label(self.frame, text=" Mobile", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e4 = tk.Entry(self.frame, width=20,font=("Helvetica", 12))
        self.lb4.grid(column=0, row=3, padx=10, pady=10)
        self.e4.grid(column=1, row=3, padx=10, pady=10)
        self.e4.insert(0,self.data[3])

        self.cb5 = ttk.Combobox(self.frame, values=["Joints Speacilist", "ENT", "Heart Specialist", "abcd"],
                                state="readonly", width=28)
        self.cb5.grid(column=1, row=4, padx=10, pady=10)
        self.lb5 = tk.Label(self.frame, text=" Department", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.lb5.grid(column=0, row=4, padx=10, pady=10)
        self.cb5.set(self.data[4])

        self.lb5 = tk.Label(self.frame, text="Specilization", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e5 = tk.Entry(self.frame, width=20,font=("Helvetica", 12) )
        self.lb5.grid(column=0, row=5, padx=10, pady=10)
        self.e5.grid(column=1, row=5, )
        self.e5.insert(0,self.data[5])

        self.lb6 = tk.Label(self.frame, text=" Address", font=("Helvetica", 20),bg=self.secondary,fg="white")
        self.e6 = tk.Entry(self.frame, width=20,font=("Helvetica", 12) )
        self.lb6.grid(column=0, row=6, padx=10, pady=10)
        self.e6.grid(column=1, row=6, padx=10, pady=10)
        self.e6.insert(0,self.data[6])


        self.bt1 = tk.Button(self.root1, text="Update", font=("Helvetica", 15),command=self.update,bg=self.secondary,fg="white")
        self.bt2 = tk.Button(self.root1, text="Delete", font=("Helvetica", 15),command=self.delete,bg=self.secondary,fg="white")
        self.lb1.pack(padx=10, pady=10)
        self.frame.pack(padx=10, pady=10)
        self.bt1.pack(padx=10, pady=10)
        self.bt2.pack(padx=10, pady=10)

        self.root1.mainloop()

    def update(self):
        id=self.ef.get()
        name=self.e2.get()
        email=self.e3.get()
        mobile=self.e4.get()
        specilization=self.e5.get()
        address=self.e6.get()
        department=self.cb5.get()
        if name==""or email=="" or mobile=="" or specilization=="" or address==""or department=="":
            messagebox.showerror("Error", "Please fill all fields")
        else:
            if verifymobile(mobile)==True and verifyemail(email)==True:
                q=f"select * from doctor where mobile='{mobile}'or email='{email}'"
                self.cr.execute(q)
                result=self.cr.fetchall()
                if len(result)<=1:
                    print(result)
                    q2=f"update doctor set name='{name}', email='{email}',mobile='{mobile}',department='{department}',specilization='{specilization}',address='{address}' where id='{id}'"
                    self.cr.execute(q2)
                    self.conn.commit()
                    messagebox.showinfo("Success", "Successfully updated",parent=self.root1)
                    self.root1.destroy()
                    self.get_values()
                else:
                    messagebox.showwarning("Error", "Number/Email Already Exists",parent =self.root1)
            else:
                messagebox.showerror("Error", "Please enter correct mobile or email",parent=self.root1)



    def delete(self):
        n=f"delete from doctor where id = {self.data[0]}"
        self.cr.execute(n)
        self.conn.commit()
        messagebox.showinfo("Success", "Doctor has been deleted",parent=self.root1)
        self.root1.destroy()
        self.get_values()


#----------------------------------------
#obj=docs2()
