import customtkinter
from PIL import ImageTk,Image
from doctor_login import Login
from patient_login import patient_login
from admin_login import admin
import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from connection import getconnection,verifyemail,verifymobile
#
# class mianwin():
#     def __init__(self):
#         self.root = tk.Tk()
#         self.root.state("zoomed")
#         self.primary = "#FFECD1"
#         self.secondary = "#3D0C02"
#         self.root.title("Main Window")
#
#         self.mainmenu=tk.Menu(self.root)
#         self.root.configure(menu=self.mainmenu)
#
#         self.admn=tk.Menu(self.mainmenu,tearoff=0)
#         self.mainmenu.add_cascade(label="Administration Services",menu=self.admn)
#         self.admn.add_command(label="Admin Login",command=admin)
#
#         self.patient=tk.Menu(self.mainmenu,tearoff=0)
#         self.mainmenu.add_cascade(label="Patient Services",menu=self.patient)
#         self.patient.add_command(label="Patient Login",command=patient_login)
#
#         self.doctor=tk.Menu(self.mainmenu,tearoff=0)
#         self.mainmenu.add_cascade(label="Doctor Services",menu=self.doctor)
#         self.doctor.add_command(label="Doctor Login",command=Login)
#
#         self.profilemenu = tk.Menu(self.mainmenu, tearoff=0)
#         self.mainmenu.add_cascade(label="Profile", menu=self.profilemenu)
#         self.profilemenu.add_command(label="logout", command=self.logout)
#
#         self.image = Image.open("../main.jpeg")
#         self.width = self.root.winfo_screenwidth()
#         self.height = self.root.winfo_screenheight()
#         self.img = self.image.resize((self.width, self.height))
#         bg = ImageTk.PhotoImage(self.img)
#
#         c = tk.Canvas(self.root, width=self.width, height=self.height, highlightbackground="black",
#                        highlightthickness=2)
#         c.pack(fill='both', expand=True)
#         c.create_image(0, 0, image=bg, anchor="nw")
#
#          # text
#         c.create_text(680, 40, font=("Times New Roman", 48, "bold"), text="Welcome To Our portal")
#         self.root.mainloop()
#
#     def logout(self):
#         msg.showinfo("Logout","Thank you for visiting us")
#         self.root.destroy()
# #--------------------------------
#obj=mianwin()

start_y = 250  # starting y position
spacing = 70  # space between buttons
x_position = 100  # x position for all buttons

adminButton = customtkinter.CTkButton(master=self.root,
                                      text="Administration Services",
                                      width=200,
                                      height=45,
                                      fg_color=("white", "#3E91AD"),
                                      border_width=3,
                                      corner_radius=7,
                                      text_color="white",
                                      command=lambda: admin_login.admin())
canvas.create_window(x_position, start_y, anchor="nw", window=adminButton)

doctorButton = customtkinter.CTkButton(master=self.root,
                                       text="Doctor Services",
                                       width=200,
                                       height=45,
                                       fg_color=("#0b3948", "#3E91AD"),
                                       border_width=3,
                                       corner_radius=7,
                                       text_color="white",
                                       command=lambda: doctor_login.Login())
canvas.create_window(x_position, start_y + spacing, anchor="nw", window=doctorButton)

patientButton = customtkinter.CTkButton(master=self.root,
                                        text="Patient Services",
                                        width=200,
                                        height=45,
                                        fg_color=("#489FB5", "#3E91AD"),
                                        border_width=3,
                                        corner_radius=7,
                                        text_color="white",
                                        command=lambda: patient_login.patient_login())
canvas.create_window(x_position, start_y + 2 * spacing, anchor="nw", window=patientButton)
