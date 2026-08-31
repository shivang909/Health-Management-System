import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox
from connection import getconnection

class dm:
    def __init__(self):
        self.font=("Arial",20,"bold")
        self.root=tk.Tk()
        self.root.state("zoomed")
        self.root.title("view category")
        self.root.configure(background="#FFECD1")
        self.primary="#FFECD1"
        self.secondary="#3D0302"

        self.conn=getconnection()
        self.cr=self.conn.cursor()

        self.lb1=tk.Label(self.root,text="Categories Details",font=("Arial",20,"bold"),fg=self.secondary,bg=self.primary)

        self.tree = ttk.Treeview(self.root,show="headings",columns=["Name","Description"])
        self.tree.heading("Name",text="Name")
        self.tree.heading("Description",text="Description")


        style = ttk.Style()   #important
        style.configure("Treeview", font=("arial",14), rowheight=30)    #important
        style.configure("Treeview.Heading", font=self.font)             #important

        self.fr=tk.Frame(self.root,bd=10,relief="sunken",bg=self.secondary)
        self.lb2=tk.Label(self.fr,text="Search Here",font=("arial",15))
        self.e2=tk.Entry(self.fr,width=30,font=self.font)
        self.bt1=tk.Button(self.fr,text="search",font=("arial",15),command=self.search)
        self.bt2=tk.Button(self.fr,text="reset",font=("arial",15),command=self.reset)
        self.lb2.grid(row=0,column=0,padx=10)
        self.e2.grid(row=0,column=1,padx=10)
        self.bt1.grid(row=0,column=2,padx=10)
        self.bt2.grid(row=0,column=3,padx=10)

        self.lb1.pack()
        self.fr.pack()
        self.tree.pack(pady=20,expand=True,fill="both")
        self.getvalues()

        self.tree.bind("<Double-1>",self.open_update)

        self.root.mainloop()

    def getvalues(self):
        s=f"select name, description from category "
        self.cr.execute(s)
        result = self.cr.fetchall()     #important
        for item in self.tree.get_children():   #important
            self.tree.delete(item)
        index=0
        for row in result:
            self.tree.insert("",index=index,values=row)
            index+=1
    def search(self):
        text=self.e2.get()
        s1=f"select name, description from category where name like '%{text}%'or description like '%{text}%'"
        self.cr.execute(s1)
        self.result=self.cr.fetchall()
        for item in self.tree.get_children():  # important
            self.tree.delete(item)
        index = 0
        for row in self.result:
            self.tree.insert("", index=index, values=row)
            index += 1
    def reset(self):
        self.e2.delete(0,"end")
        self.getvalues()

    def open_update(self,event):
        id=self.tree.selection()[0]
        print(id)
        metadata=self.tree.item(id)
        print(metadata)
        self.data=metadata["values"]
        print(self.data)

        self.root1=tk.Toplevel()
        self.root1.geometry("500x500")
        self.root1.title("Update Category")
        self.root1.configure(background=self.primary)
        self.txt=tk.Label(self.root1,text=" UPDATE CATEGORIES",font=("Arial",15),fg=self.secondary,bg=self.primary)

        self.frame1=tk.Frame(self.root1,bd=10, relief="sunken", bg=self.secondary)
        self.lb2 = tk.Label(self.frame1, text=" Enter Name", font=("arial", 15),bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.frame1, font=("arial", 15))
        self.e2.insert(0,self.data[0])


        self.lb3 = tk.Label(self.frame1, text=" Add Description", font=("arial", 15),bg=self.secondary,fg="white")
        self.e3 = tk.Entry(self.frame1, font=("arial", 15))
        self.e3.insert(0,self.data[1])

        self.lb2.grid(row=0, column=1, pady=20)
        self.e2.grid(row=0, column=2, pady=20)
        self.lb3.grid(row=1, column=1, pady=20)
        self.e3.grid(row=1, column=2, pady=20)

        self.frame2=tk.Frame(self.root1,bd=10, relief="sunken", bg=self.secondary)

        #self.bt3=tk.Button(self.frame2,text="update",font=("Arial",15),command=self.update)
        self.bt4=tk.Button(self.frame2,text="delete",font=("Arial",15),command=self.delete,bg=self.secondary,fg="white")
        #self.bt3.grid(row=0,column=0,padx=10,pady=10)
        self.bt4.grid(row=0,column=1,padx=10,pady=10)

        self.txt.pack()
        self.frame1.pack()
        self.frame2.pack()

        self.root1.mainloop()

 #   def update(self):
  #      name=self.e2.get()
   #     description=self.e3.get()
    #    if name=="" or description=="":
     #       messagebox.showwarning("Error","Please Enter Name/Description",parent=self.root1)
      #  else:
       ##    self.cr.execute(s1)
         #   self.result=self.cr.fetchall()
          #  if len(self.result)==1:
           #     messagebox.showwarning("Error","Name Already Exists",parent=self.root1)
            #else:
             #   s=f"update category set name={name} and description={description}"
              #  self.cr.execute(s)
               # self.conn.commit()
                #self.root1.destroy()
                #messagebox.showinfo("Success", "Name/description successfully updated")
                #self.getvalues()

    def delete (self):
        b = f"delete from category where name='{self.data[0]}'"
        self.cr.execute(b)
        self.conn.commit()
        messagebox.showinfo("Success", "Successfully deleted")
        self.getvalues()


#---------------------------------------------
#obj = dm()
