import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from connection import getconnection

class category:
    def __init__(self):
        self.font=("Segoe UI",20)
        self.root = tk.Tk()
        self.root.title("Add Categories")
        self.root.geometry("600x500")
        self.conn=getconnection()
        self.cr=self.conn.cursor()
        self.root.configure(background="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0C02"

        self.lb1=tk.Label(self.root ,text=" ADD CATEGORIES",font=("arial",20,"bold"),pady=20,bg=self.primary,foreground="brown")


        self.frame=tk.Frame(self.root,bg=self.secondary)
        self.lb2=tk.Label(self.frame,text=" Enter Name",font=("arial",20),bg=self.secondary,foreground="white")
        self.e2=tk.Entry(self.frame,font=("arial",16))

        self.lb3=tk.Label(self.frame,text=" Add Description",font=("arial",20),bg=self.secondary,foreground="white")
        self.e3=tk.Entry(self.frame,font=("arial",16))

        self.lb2.grid(row=0,column=1,padx=10,pady=10)
        self.e2.grid(row=0,column=2,padx=10,pady=10)
        self.lb3.grid(row=1,column=1,padx=10,pady=10)
        self.e3.grid(row=1,column=2,padx=10,pady=10)



        self.bt1=tk.Button(self.root,text="submit",font=self.font,command=self.submit,bg=self.secondary,fg="white")
        self.lb1.pack()
        self.frame.pack()
        self.bt1.pack()

        self.root.mainloop()

    def submit(self):
        name=self.e2.get()
        description=self.e3.get()
        if name=="" or description=="":
            msg.showwarning("Error","Name and Description cannot be empty")

        else:
            s=f"insert into category values('{name}','{description}')"
            self.cr.execute(s)
            self.conn.commit()
            msg.showinfo("Success","Category added")
            self.reset()
            self.conn.close()
    def reset(self):
        self.e2.delete(0,tk.END)
        self.e3.delete(0,tk.END)




#obj=category()
