from tkinter import messagebox

import add_appointment
import all_appointment
from view_patient import viewpatient
from addpatient import AddPatient
from addadmin import  main      # another syntax  import view admin in (command=viewadmin.demo20)
from viewadmin import demo20
import tkinter as tk
import add_categories
import view_category
import change_password
from add_doctor import docs
from view_doctor import docs2
from connection import getconnection, verifyemail,verifymobile
from PIL import ImageTk,Image

class dash1:
    def __init__(self,admininfo):
        self.admininfo = admininfo[0]
        print("-------------")
        print(self.admininfo)


        self.root=tk.Toplevel()
        self.root.title("Admin Dashboard")
        self.root.state("zoomed")

        self.mainmenu=tk.Menu(self.root)
        self.root.configure(menu=self.mainmenu)

        self.adminmenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label=" Manage Admin",menu=self.adminmenu)
        self.adminmenu.add_command(label="Add Admin",command=main)
        self.adminmenu.add_command(label="View Admin",command=demo20)

        self.categorymenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label=" Manage Category",menu=self.categorymenu)
        self.categorymenu.add_command(label="Add Category",command=add_categories.category)
        self.categorymenu.add_command(label="View Category",command=view_category.dm)


        self.patientmenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label=" Manage Patient",menu=self.patientmenu)
        self.patientmenu.add_command(label="add patient", command=AddPatient)
        self.patientmenu.add_command(label="view patient", command=viewpatient)

        self.doctmenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label=" Manage Doctors",menu=self.doctmenu)
        self.doctmenu.add_command(label="Add Doctor", command=docs)
        self.doctmenu.add_command(label="View Doctor", command=docs2)

        self.appoint = tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label="Appointments", menu=self.appoint)
        self.appoint.add_command(label="View All Appointments",command=all_appointment.Main)

        self.profilemenu = tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label=" Manage Profile", menu=self.profilemenu)
        self.profilemenu.add_command(label=" change password",command=lambda: change_password.change_password(self.admininfo[2]))
        self.profilemenu.add_command(label="Logout", command=self.logout)

        self.image = Image.open("healthmanagement.jpg")
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.img = self.image.resize((self.width, self.height))
        bg = ImageTk.PhotoImage(self.img)

        c = tk.Canvas(self.root, width=self.width, height=self.height, highlightbackground="black", highlightthickness=2)
        c.pack(fill='both', expand=True)
        c.create_image(0, 0, image=bg, anchor="nw")

        # text
        c.create_text(680, 40, font=("Times New Roman", 48, "bold"), text="HMS")




        self.root.mainloop()
    def logout(self):
        self.root.destroy()

#-------------------------------------------
# obj=dash1()
