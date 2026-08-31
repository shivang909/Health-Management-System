import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox
import pymysql
from connection import getconnection,verifyemail,verifymobile

class demo20:
    def __init__(self):
        self.root = tk.Tk()
        self.root.state("zoomed")
        self.font=("Arial", 14)
        self.root.configure(bg="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0C02"

        self.conn=getconnection()
        self.cr=self.conn.cursor()


        self.txt1=tk.Label(self.root,text="View Admin Details",font=("Arial",40),pady=10,bg=self.primary,fg=self.secondary)
        self.searchframe=tk.Frame(self.root,bd=10,bg=self.secondary,relief="sunken")
        self.lb1=tk.Label(self.searchframe,text="enter text",font=("Arial",25),bg=self.secondary,fg="white")
        self.lb1.grid(row=0,column=0,padx=10,pady=10)
        self.e1=tk.Entry(self.searchframe,font=("Arial",20))
        self.e1.grid(row=0,column=1,padx=10,pady=10)
        self.bt1=tk.Button(self.searchframe,text="Search",font=self.font,command=self.search,bg=self.secondary,fg="white")
        self.bt1.grid(row=0,column=2,padx=10,pady=10)
        self.bt1=tk.Button(self.searchframe,text="Reset",font=self.font,command=self.reset,bg=self.secondary,fg="white")
        self.bt1.grid(row=0,column=3,padx=10,pady=10)
       # self.delete = tk.Button(self.searchframe, text="delete", pady=10, font=self.font,command=self.delete)
        #self.delete.grid(row=0,column=4,padx=10,pady=10)

       # self.txt1.pack()
        #self.searchframe.pack(pady=20)

        self.admintable=ttk.Treeview(self.root,show="headings",columns=['id','name','email','mobile','role'])
        self.admintable.heading('id', text='ID')
        self.admintable.heading('name', text='Name')
        self.admintable.heading('email', text='Email')
        self.admintable.heading('mobile', text='Mobile')
        self.admintable.heading('role', text='Role')

        self.txt1.pack()
        self.admintable.pack(pady=10,expand=True,fill="both")
        self.searchframe.pack(pady=10)
        self.get_values()

        style=ttk.Style()
        style.configure("Treeview",font=self.font,rowheight=30)
        style.configure("Treeview.Heading",font=self.font)

        self.admintable.bind("<Double-1>",self.open_update_window)
        self.admintable.bind("<ButtonRelease-1>",self.delete_button)

        self.root.mainloop()

    def get_values(self):
        q = f"select id,name,email,mobile,role from admin"
        self.cr.execute(q)
        result = self.cr.fetchall()
        for item in self.admintable.get_children():
            self.admintable.delete(item)
        index=0
        for i in result:
            self.admintable.insert('', index=index, values=i)
            index+=1

    def search(self):
        text=self.e1.get()
        s=f"select id,name,email,mobile,role from admin where name like '%{text}%'or email like '%{text}%'or mobile like '%{text}%'"
        self.cr.execute(s)
        result = self.cr.fetchall()
        for item in self.admintable.get_children():
            self.admintable.delete(item)
        index = 0
        for i in result:
            self.admintable.insert('', index=index, values=i)
            index += 1

    def reset(self):
        self.e1.delete(0,tk.END)
        self.get_values()

    def open_update_window(self,event):

        id=self.admintable.selection()[0]
        print(id)
        metadata=self.admintable.item(id)
        print(metadata)
        data=metadata["values"]
        print(data)

        self.root1=tk.Toplevel(self.root)
        self.root1.title("Update Admin")
        self.root1.geometry("500x500")
        self.root1.configure(bg=self.primary)
        self.txt1 = tk.Label(self.root1, text="UPDATE ADMIN", pady=20, font=self.font,bg=self.primary,fg=self.secondary)

        self.fr1 = tk.Frame(self.root1,bd=10,bg=self.secondary,relief="sunken")

        self.txt3 = tk.Label(self.fr1, text="Enter name", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.fr1, font=self.font)
        self.txt3.grid(row=1, column=1)
        self.e2.grid(row=1, column=2)
        self.e2.insert(0,data[1])

        self.txt4 = tk.Label(self.fr1, text="Enter Email", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.fr1, font=self.font)
        self.txt4.grid(row=2, column=1)
        self.e3.grid(row=2, column=2)
        self.e3.insert(0,data[2])

        self.txt5 = tk.Label(self.fr1, text="Enter mobile_no", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e4 = tk.Entry(self.fr1, font=self.font)
        self.txt5.grid(row=3, column=1)
        self.e4.grid(row=3, column=2)
        self.e4.insert(0,data[3])

        self.txt6 = tk.Label(self.fr1, text="Admin id", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.e5 = tk.Entry(self.fr1, font=self.font)
        self.txt6.grid(row=0, column=1)
        self.e5.grid(row=0, column=2)
        self.e5.insert(0,data[0])
        self.e5["state"]="readonly"

        self.cb1 = ttk.Combobox(self.fr1, values=["super admin", "admin"], state="readonly")
        self.txt7 = tk.Label(self.fr1, text="Enter role", pady=20, font=self.font,bg=self.secondary,fg="white")
        self.cb1.grid(row=4, column=2)
        self.txt7.grid(row=4, column=1)
        self.cb1.set(data[4])

        self.update = tk.Button(self.root1, text="update", pady=10, font=("arial",12),command=self.update,bg=self.secondary,fg="white")
     #self.delete = tk.Button(self.root1, text="delete", pady=10, font=("arial",12),command=self.delete)
        self.txt1.pack()
        self.fr1.pack()
        self.update.pack()
     # self.delete.pack()

    def delete_button(self,event):
        id = self.admintable.selection()[0]
        print(id)
        metadata = self.admintable.item(id)
        print(metadata)
        self.data = metadata["values"]
        print(self.data[0])

        self.bt1=tk.Button(self.searchframe,text="delete",pady=10,font=("arial",12),command=self.delete)
        self.bt1.grid(row=0,column=4)



    def delete(self):
        selected = self.admintable.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a row first")
            return  # messagebox will appear which will prevent from crashing the function
        self.id1 =self.data[0]


        s2=f"delete from admin where id='{self.id1}'"
        self.cr.execute(s2)
        self.conn.commit()
        messagebox.showinfo("Success", "Successfully deleted")
        self.get_values()

    def update(self):
        id=self.e5.get()
        name=self.e2.get()
        email=self.e3.get()
        mobile=self.e4.get()
        role=self.cb1.get()
        if name=="" or email=="" or mobile==""or role=="":
            messagebox.showwarning("Error","Please fill all fields",parent=self.root1)
        else:
            if verifymobile(mobile)==True and verifyemail(email)==True:
                q1=f"select * from admin where email='{email}'or mobile='{mobile}'"
                self.cr.execute(q1)
                result=self.cr.fetchall()
                if len(result)<=1:
                    s1=f"update admin set name='{name}' ,email='{email}' ,mobile='{mobile}' ,role='{role}' where id='{id}'"
                    self.cr.execute(s1)
                    self.conn.commit()
                    self.root1.destroy()
                    messagebox.showinfo("Success", "Admin successfully updated")
                    self.get_values()
                else:
                    messagebox.showerror("Error","Number/Email Already exists")


            else:
                messagebox.showwarning("Error","invalid mobile number/email",parent=self.root1)




        self.root1.mainloop()

    #---------------------------
#obj=demo20()

