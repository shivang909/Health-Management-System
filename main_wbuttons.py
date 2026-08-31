#  +++++  TITLE PAGE    +++++
import tkinter.messagebox as mbox
import patient_login
import doctor_login
from tkinter import *
from PIL import Image, ImageTk
import customtkinter
import admin_login
from admin_dashboard import add_categories , view_category

class titlePage:
    def __init__(self):
        # window
        self.root = Tk()
        self.root.state('zoomed')
        self.root.title(' Hospital Management System')
        self.root.config(background='#FFECD1')

        img = Image.open('main.jpeg')
        width = int(self.root.winfo_screenwidth())
        height = int(self.root.winfo_screenheight())
        # print(width, height)
        img = img.resize((width, height))
        bg = ImageTk.PhotoImage(img)

        canvas = Canvas(self.root, width=self.root.winfo_width(), height=self.root.winfo_height())
        canvas.pack(fill='both', expand=True)

        canvas.create_image(0, 0, image=bg, anchor='nw')

        # canvas.create_text(400, 30, text='Hospital Management System', font=("Optima", 55, 'bold'), fill="#387780",
        #                    anchor='nw', )

        canvas.create_text(290, 170, text='Welcome', font=("Constantia", 60, 'bold'), fill="#387780")

        adminButton = customtkinter.CTkButton(master=self.root,
                                              text="Administration Services",
                                              width=160,
                                              height=45,
                                              fg_color=("#0b3948", "#3E91AD"),
                                              border_width=3,
                                              corner_radius=7,
                                              text_color="white",
                                              command=lambda: admin_login.admin())
        adminWindow = canvas.create_window(20, 250, anchor="nw", window=adminButton)

        DoctorButton = customtkinter.CTkButton(master=self.root,
                                                text="Doctor Services",
                                                width=160,
                                                height=45,
                                                fg_color=("#0b3948", "#3E91AD"),
                                                border_width=3,
                                                corner_radius=7,
                                                text_color="white",
                                                command=lambda: doctor_login.Login()
                                                )
        teacherWindow = canvas.create_window(200, 250, anchor="nw", window=DoctorButton)

        patientButton = customtkinter.CTkButton(master=self.root,
                                                text="Patient Services",
                                                width=160,
                                                height=45,
                                                fg_color=("#0b3948", "#3E91AD"),
                                                border_width=3,
                                                corner_radius=7,
                                                text_color="white",
                                                command=lambda: patient_login.patient_login()
                                                )
        studentWindow = canvas.create_window(400, 250, anchor="nw", window=patientButton)

        canvas.create_text(1000, 150, text='Leave?', font=("Constantia", 60, 'bold'), fill="#387780",
                           anchor='nw')
        leave = customtkinter.CTkButton(master=self.root,
                                        text="Exit",
                                        width=160,
                                        height=45,
                                        fg_color=("#0b3948", "#3E91AD"),
                                        border_width=3,
                                        corner_radius=7,
                                        text_color="white",
                                        command=self.leave)
        leaveWindow = canvas.create_window(1000, 250, anchor="nw", window=leave)
        self.root.mainloop()

    def leave(self):
        mbox.showinfo("thanking you","Visit Us Again",parent=self.root)
        self.root.destroy()


titlePage()