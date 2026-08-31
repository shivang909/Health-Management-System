import doctor_treatment_for_doctor
import add_doctor
import view_appointment_doctor
import add_appointment
import view_bill
from billing import Bill
from PIL import ImageTk,Image
import search_diagnose
from tkinter import messagebox      # another syntax  import view admin in (command=viewadmin.demo20)
import tkinter as tk
import tkinter.ttk as ttk
from add_doctor import docs
from view_doctor import docs2
import doctors_change_password



class dash:
    def __init__(self,docinfo):
        self.docinfo = docinfo[0]
        print("/--------")
        print(self.docinfo)
        self.root = tk.Toplevel()
        self.root.state("zoomed")
        self.root.title("Doctors Dashboard")

        self.mainmenu = tk.Menu(self.root)
        self.root.configure(menu=self.mainmenu)

        self.doctormenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label="Doctor Menu",menu=self.doctormenu)
        self.doctormenu.add_command(label="change password", command=lambda :doctors_change_password.doccpass(self.docinfo[2]))



        self.searchmenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label="search patient",menu=self.searchmenu)
        self.searchmenu.add_command(label="get patient details",command=lambda :search_diagnose.Doctordashboard(self.docinfo))

        self.dc=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label="Doctors's Treatment",menu=self.dc)
        self.dc.add_command( label="view treatment details",command=lambda:doctor_treatment_for_doctor.Mains(self.docinfo[0]))

        self.bills = tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label="Bills", menu=self.bills)
        self.bills.add_command(label="Generate Bills", command=lambda:Bill(self.docinfo[0]))
        self.bills.add_command(label="view Bills",command=lambda:view_bill.Main(self.docinfo[0]))

        self.appoint = tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label="Appointments", menu=self.appoint)
        self.appoint.add_command(label="Add Appointment",command=add_appointment.Register)
        self.appoint.add_cascade(label="View Appointments",command=lambda:view_appointment_doctor.Main(docinfo[0][0]))



        self.profilemenu = tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label="Profile", menu=self.profilemenu)
        self.profilemenu.add_command(label="logout", command=self.logout)





        self.image = Image.open("OIPo.webp")
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.img = self.image.resize((self.width, self.height))
        bg = ImageTk.PhotoImage(self.img)

        c = tk.Canvas(self.root, width=self.width, height=self.height, highlightbackground="black",
                      highlightthickness=2)
        c.pack(fill='both', expand=True)
        c.create_image(0, 0, image=bg, anchor="nw")

        # text
        c.create_text(680, 40, font=("Times New Roman", 48, "bold"), text="Welcome Doctor")

        self.root.mainloop()
    def logout(self):
        messagebox.showinfo("Logout","Thank you for visiting us")
        self.root.destroy()

#------------------------------------------
#obj =dash()