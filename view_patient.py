from tkinter import messagebox      # another syntax  import view admin in (command=viewadmin.demo20)
import tkinter as tk
import tkinter.ttk as ttk
from connection import getconnection, verifymobile, verifyemail

class viewpatient:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("View Patient")
        self.root.state("zoomed")
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        self.root.configure(bg="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0C02"

        self.lb1 = tk.Label(self.root, text="View Patients", font=("helvetica", 20, "bold"),fg=self.secondary, bg=self.primary)

        self.tree = ttk.Treeview(self.root, show="headings",
                                 columns=["Id", "Name", "email", "mobile", "father's name", "mother's name","aadhar" ,"address","gender","health id"])
        self.tree.heading("Id", text="Id")
        self.tree.heading("Name", text="Name")
        self.tree.heading("email", text="Email")
        self.tree.heading("mobile", text="Mobile")
        self.tree.heading("father's name", text="father's name")
        self.tree.heading("mother's name", text="mother's name")
        self.tree.heading("aadhar", text="Aadhar")
        self.tree.heading("address", text="Address")


        style = ttk.Style()
        style.configure("Treeview", font=("arial", 14), rowheight=30)  # important
        style.configure("Treeview.Heading", font=("helvetica", 20,))

        self.tree.bind("<Double-1>", self.open_update)

        self.frame = tk.Frame(self.root, bd=10, relief="sunken",bg=self.secondary)
        self.lb2 = tk.Label(self.frame, text="enter text", font=("helvetica", 20,),bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.frame, font=("helvetica", 20))
        self.bt1 = tk.Button(self.frame, text="search", font=("helvetica", 15), command=self.search,bg=self.secondary,fg="white")
        self.bt2 = tk.Button(self.frame, text="reset", font=("helvetica", 15), command=self.reset,bg=self.secondary,fg="white")
        self.lb2.grid(row=0, column=0, padx=10, pady=10)
        self.e2.grid(row=0, column=1, padx=10, pady=10)
        self.bt1.grid(row=0, column=2, padx=10, pady=10)
        self.bt2.grid(row=0, column=3, padx=10, pady=10)

        self.lb1.pack(padx=10, pady=10)
        self.tree.pack(pady=10, expand=True, fill="both")
        self.frame.pack(padx=10, pady=10)
        self.get_values()

        self.root.mainloop()

    def get_values(self):
        a = f"select id,name,email,mobile,f_name,m_name,aadhar,address,gender from add_patient"
        self.cr.execute(a)
        result = self.cr.fetchall()
        for item in self.tree.get_children():
            self.tree.delete(item)
        index = 0
        for row in result:
            self.tree.insert("", index=index, values=row)
            index += 1

    def search(self):
        e2 = self.e2.get()
        a = f"select * from add_patient where name like '%{e2}%' or email like '%{e2}%' or mobile like '%{e2}%' or f_name like '%{e2}%' or m_name like '%{e2}%' or address like '%{e2}%'  or aadhar like '%{e2}%'  or health_id like '%{e2}%'"
        self.cr.execute(a)
        self.conn.commit()
        result = self.cr.fetchall()
        for item in self.tree.get_children():
            self.tree.delete(item)
        index = 0
        for row in result:
            self.tree.insert("", index=index, values=row)
            index += 1

    def reset(self):
        self.e2.delete(0, "end")
        self.get_values()
        self.root.mainloop()
    def open_update(self,event):
        id=self.tree.selection()
        metadata=self.tree.item(id)
        data=metadata["values"]
        print(data)
        self.data1=data[0]
        print(self.data1)

        self.root1=tk.Toplevel()
        self.root1.geometry("600x800")
        self.root1.title("Update Patient")
        self.root1.configure(background=self.primary)

        self.txt = tk.Label(self.root1, text="Add Patient", font=("Arial", 20, "bold"), fg=self.secondary, bg=self.primary)

        self.frame = tk.Frame(self.root1, bg=self.secondary, relief="sunken", bd=10)

        self.lb9 = tk.Label(self.frame, text="Id", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e9 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb9.grid(row=0, column=0, padx=10, pady=10)
        self.e9.grid(row=0, column=1, padx=10, pady=10)
        self.e9.insert(0,data[0])
        self.e9.state=["readonly"]


        self.lb1 = tk.Label(self.frame, text="Name", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e1 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb1.grid(row=1, column=0, padx=10, pady=10)
        self.e1.grid(row=1, column=1, padx=10, pady=10)
        self.e1.insert(0,data[1])

        self.lb2 = tk.Label(self.frame, text="Email", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb2.grid(row=2, column=0, padx=10, pady=10)
        self.e2.grid(row=2, column=1, padx=10, pady=10)
        self.e2.insert(0,data[2])

        self.lb3 = tk.Label(self.frame, text="Mobile", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb3.grid(row=3, column=0, padx=10, pady=10)
        self.e3.grid(row=3, column=1, padx=10, pady=10)
        self.e3.insert(0,data[3])

        self.lb4 = tk.Label(self.frame, text="Father's name", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e4 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb4.grid(row=4, column=0, padx=10, pady=10)
        self.e4.grid(row=4, column=1, padx=10, pady=10)
        self.e4.insert(0,data[4])

        self.lb5 = tk.Label(self.frame, text="Mother's name", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e5 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb5.grid(row=5, column=0, padx=10, pady=10)
        self.e5.grid(row=5, column=1, padx=10, pady=10)
        self.e5.insert(0,data[5])

        self.lb6 = tk.Label(self.frame, text="Aadhar", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e6 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb6.grid(row=6, column=0, padx=10, pady=10)
        self.e6.grid(row=6, column=1, padx=10, pady=10)
        self.e6.insert(0,data[6])

        self.lb7 = tk.Label(self.frame, text="Address", font=("Arial", 15),bg=self.secondary,fg="white")
        self.e7 = tk.Entry(self.frame, font=("Arial", 15))
        self.lb7.grid(row=7, column=0, padx=10, pady=10)
        self.e7.grid(row=7, column=1, padx=10, pady=10)
        self.e7.insert(0,data[7])

        self.lb8 = tk.Label(self.frame, text="Gender", font=("Arial", 15),bg=self.secondary,fg="white")
        self.cb8 = ttk.Combobox(self.frame, font=("Arial", 15), values=["male", "Female", "Others"], state="readonly")
        self.lb8.grid(row=8, column=0, padx=10, pady=10)
        self.cb8.grid(row=8, column=1, padx=10, pady=10)
        self.cb8.set(data[8])


        self.bt1 = tk.Button(self.root1, text="update", font=("Arial", 20),bg=self.secondary,fg="white",command=self.update)
        self.bt2 = tk.Button(self.root1, text="delete", font=("Arial", 20),bg=self.secondary,fg="white",command=self.delete)

        self.txt.pack(padx=10, pady=10)
        self.frame.pack(padx=10, pady=10)
        self.bt1.pack(padx=10, pady=10)
        self.bt2.pack(padx=10, pady=10)
        self.root1.mainloop()

    def update(self):
        id=self.e9.get()
        name=self.e1.get()
        email=self.e2.get()
        mobile=self.e3.get()
        f_name=self.e4.get()
        m_name=self.e5.get()
        aadhar=self.e6.get()
        address=self.e7.get()
        gender=self.cb8.get()
        health_id=self.e10.get()

        if len(name) == "" or email == "" or mobile == "" or f_name == "" or m_name == "" or aadhar == "" or address == "" or gender == ""  or health_id == "":
            messagebox.showerror("Error", "Please enter all fields")


        else:
            if len(name) < 3:
                messagebox.showerror("Error", "name too short")
            if verifyemail(email) == True and verifymobile(mobile) == True:
                if len(self.e6.get()) == 12 and len(self.e10.get()) == 6: # error111111111111111111111111111111111111111111111111111111
                    s=f"select * from add_patient where mobile='{mobile}'or email='{email}'"
                    self.cr.execute(s)
                    result=self.cr.fetchall()
                    if len(result)<=1:
                        s1=f"update  add_patient set name='{name}' ,email='{email}',mobile='{mobile}',f_name='{f_name}',m_name='{m_name}',aadhar='{aadhar}',address='{address}',gender='{gender}',health_id='{health_id}') where id={self.data1}"
                        self.cr.execute(s1)
                        self.conn.commit()
                        messagebox.showinfo("Success", "Successfully updated", parent=self.root1)
                        self.root1.destroy()
                        self.get_values()
                    else:
                        messagebox.showwarning("Error", "Number/Email Already Exists", parent=self.root1)

                else:
                    messagebox.showerror("Error", "Incomplete aadhar/health_id", parent=self.root1)
            else:
                messagebox.showerror("Error", "Please enter correct mobile or email", parent=self.root1)

    def delete(self):
        n = f"delete from add_patient where id = {self.data1}"
        self.cr.execute(n)
        self.conn.commit()
        messagebox.showinfo("Success", "Doctor has been deleted", parent=self.root1)
        self.root1.destroy()
        self.get_values()


#---------------------------------------
#obj=viewpatient()
