import view_appointment_patient
import health_card
from tkinter import messagebox      # another syntax  import view admin in (command=viewadmin.demo20)
import tkinter as tk
import tkinter.ttk as ttk
from PIL import ImageTk, Image
import add_appointment
from patient_change_password import cpatient



class patient_dash:
    def __init__(self,admininfo):
        self.admininfo = admininfo[0]
        print("-------------")
        print(self.admininfo)

        self.root = tk.Toplevel()
        self.root.title("patient dashboard")
        self.root.state("zoomed")

        self.mainmenu=tk.Menu(self.root)
        self.root.configure(menu=self.mainmenu)

        self.managemenu=tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label="Manage Profile", menu=self.managemenu)
        self.managemenu.add_command(label="change password", command=lambda :cpatient(self.admininfo[2]))

        self.healthmenu=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label="Health Card", menu=self.healthmenu)
     #   self.healthmenu.add_command(label="health card services", command=health_card.PatientDashboard)
        # Use the currently logged-in patient's data instead of hard-coded demo data.
        patient_data = self.admininfo

        self.healthmenu.add_command(label="Patient's Health Card", command=lambda: health_card.PatientDashboard(patient_data))

        self.appoint=tk.Menu(self.mainmenu,tearoff=0)
        self.mainmenu.add_cascade(label="Appointment", menu=self.appoint)
        self.appoint.add_command(label="Add Appointments", command=lambda: add_appointment.Register(self.admininfo))
        self.appoint.add_command(label="View Appointments", command=lambda:view_appointment_patient.Main(self.admininfo[1]))

        self.logout=tk.Menu(self.mainmenu, tearoff=0)
        self.mainmenu.add_cascade(label="Logout", menu=self.logout)
        self.logout.add_command(label="Logout", command=self.root.destroy)

        self.image = Image.open("patient_dash.jpg")
        self.width = self.root.winfo_screenwidth()
        self.height = self.root.winfo_screenheight()
        self.img = self.image.resize((self.width, self.height))
        bg = ImageTk.PhotoImage(self.img)

        c = tk.Canvas(self.root, width=self.width, height=self.height, highlightbackground="black",
                      highlightthickness=2)
        c.pack(fill='both', expand=True)
        c.create_image(0, 0, image=bg, anchor="nw")

        # text
        c.create_text(680, 40, font=("Times New Roman", 48, "bold"), text="Your Health Is Our Priority")

        self.root.mainloop()

#-------------------------
# obj=patient_dash()