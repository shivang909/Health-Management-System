from tkinter import *
import tkinter.ttk as ttk
import tkinter as tk
from tkinter import messagebox as msg
from connection import getconnection
from tkcalendar import DateEntry
from datetime import datetime, timedelta

class Register:
    def __init__(self, patie_info):
        self.root = Tk()
        self.root.title("HEALTH CARE HOSPITAL || APPOINTMENT")
        self.root.state("zoomed")
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        menu_bar = Menu(self.root)
        self.root.config(menu=menu_bar)
        services_menu = Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Services", menu=services_menu)
        services_menu.add_command(label="Consultation", command=self.show_consultation)
        services_menu.add_command(label="Emergency", command=self.show_emergency)
        services_menu.add_command(label="Surgery", command=self.show_surgery)
        appointment_label = Label(self.root, text="Book An Appointment", font=("Times New Roman", 35, 'bold'), foreground="black")
        appointment_label.pack(pady=10)
        self.appointment_frame = Frame(self.root,relief=SOLID,bd=2)
        self.appointment_frame.pack(pady=10)
        self.lb2 = Label(self.appointment_frame, text="Patient Name:", font=("Arial", 20,))
        self.lb2.grid(row=1, column=0, padx=2, pady=2,sticky=W)
        self.txt2 = Entry(self.appointment_frame, font=("Arial", 15,), width=29, relief=SOLID)
        self.txt2.grid(row=1, column=1, padx=2, pady=2,sticky=W)
        self.txt2.insert(0, patie_info[1])
        self.txt2.configure(state='readonly')
        self.lb3 = Label(self.appointment_frame, text="Patient DOB:", font=("Arial", 20,))
        self.lb3.grid(row=2, column=0, padx=2, pady=2,sticky=W)
        self.date_entry = DateEntry(self.appointment_frame, width=51, background='azure', foreground='black', relief=SOLID,date_pattern="dd/mm/yyyy")
        self.date_entry.grid(row=2, column=1, padx=2, pady=2,sticky=W)
        name_label = Label(self.appointment_frame, text="Select Gender:", font=("Arial", 20,))
        name_label.grid(row=3, column=0, padx=2, pady=2,sticky=W)
        self.cb1 = ttk.Combobox(self.appointment_frame, values=("Male", "Female", "Other"), state='readonly', width=38,font=("Arial", 11), style="ttk.Combobox.TCombobox")
        self.cb1.grid(row=3, column=1, pady=2, padx=2,sticky=W)
        self.cb1.set("Select Gender")
        name_label = Label(self.appointment_frame, text="Patient Mobile:", font=("Arial", 20,))
        name_label.grid(row=4, column=0, padx=2, pady=2,sticky=W)
        self.txt3 = Entry(self.appointment_frame, font=("Arial", 15,), width=29, relief=SOLID)
        self.txt3.grid(row=4, column=1, padx=2, pady=2,sticky=W)
        self.lb1 = Label(self.appointment_frame, text="Patient Email:", font=("Arial", 20,))
        self.lb1.grid(row=5, column=0, padx=2, pady=2,sticky=W)
        self.txt1 = Entry(self.appointment_frame, font=("Arial", 15,), width=29, relief=SOLID)
        self.txt1.grid(row=5, column=1, padx=2, pady=2,sticky=W)
        name_label = Label(self.appointment_frame, text="Select City:", font=("Arial", 20,))
        name_label.grid(row=6, column=0, padx=2, pady=2,sticky=W)
        self.cb2 = ttk.Combobox(self.appointment_frame, values=(
        "Amritsar", "Bhatinda", "Chandigarh", "Faridkot", "Fatehgarh", "Gurdaspur", "Hoshiarpur", "Jalandhar",
        "Ludhiana", "Patiala", "Ropar", "Rupnagar", "sangruru", "TaranTaran"), state='readonly', width=38,font=("Arial", 11), style="ttk.Combobox.TCombobox")
        self.cb2.grid(row=6, column=1, pady=2, padx=2,sticky=W)
        self.cb2.set("Select City")
        name_label = Label(self.appointment_frame, text="New Patient:", font=("Arial", 20,))
        name_label.grid(row=7, column=0, padx=2, pady=2,sticky=W)
        self.cb3 = ttk.Combobox(self.appointment_frame, values=("Yes", "No"), state='readonly', width=38, font=("Arial", 11),style="ttk.Combobox.TCombobox")
        self.cb3.grid(row=7, column=1, pady=2, padx=2,sticky=W)
        self.cb3.set("Select Patient")
        self.lb4 = Label(self.appointment_frame, text="Select Date:", font=("Arial", 20,))
        self.lb4.grid(row=8, column=0, padx=2, pady=2,sticky=W)
        self.date_entry1 = DateEntry(self.appointment_frame, width=51, background='azure', foreground='black', relief=SOLID,date_pattern="dd/mm/yyyy")
        self.date_entry1.grid(row=8, column=1, padx=2, pady=2,sticky=W)
        name_label = Label(self.appointment_frame, text="Select Time:", font=("Arial", 20,))
        name_label.grid(row=9, column=0, padx=2, pady=2,sticky=W)
        self.cb4 = ttk.Combobox(self.appointment_frame,width=51, values=self.generate_time_options(), state="readonly")
        self.cb4.grid(row=9, column=1, padx=2, pady=2,sticky=W)
        self.cb4.set("Select Time")
        service_label = Label(self.appointment_frame, text="Service Required:", font=("Arial", 20,))
        service_label.grid(row=10, column=0, padx=2, pady=2,sticky=W)
        self.cb5 = ttk.Combobox(self.appointment_frame, values=("Consultation", "Emergency", "Surgery",), state='readonly',width=38, font=("Arial", 11), style="ttk.Combobox.TCombobox")
        self.cb5.grid(row=10, column=1, pady=2, padx=2,sticky=W)
        self.cb5.set("Select Service")
        service_label = Label(self.appointment_frame, text="Select Doctor:", font=("Arial", 20,))
        service_label.grid(row=11, column=0, padx=2, pady=2, sticky=W)
        self.cb6 = ttk.Combobox(self.appointment_frame, values=self.getdoctor(),state='readonly', width=38, font=("Arial", 11), style="ttk.Combobox.TCombobox")
        self.cb6.grid(row=11, column=1, pady=2, padx=2, sticky=W)
        self.cb6.set("Select Doctor")
        book_button = Button(self.root, text="Book Appointment", font=('Arial', 15,), bg='GREEN',foreground="white", command=self.book_appointment)
        book_button.pack(pady=15)

        self.root.mainloop()

    def select_doctor(self):
        select_doctor = self.select_doctor.get_doctor()
        self.result_label = tk.Label(self.root, text=f"Selected Date: {select_doctor()}")
        self.result_label.pack(pady=10)

    def generate_time_options(self):
        time_options = []
        current_time = datetime.strptime("00:00", "%H:%M")
        for _ in range(96):
            time_options.append(current_time.strftime("%I:%M %p"))
            current_time += timedelta(minutes=15)
        return time_options

    def show_consultation(self):
        msg.showinfo("Consultation Service", "We offer various consultation services with specialists.")

    def show_emergency(self):
        msg.showinfo("Emergency Service", "We provide 24/7 emergency services.")

    def show_surgery(self):
        msg.showinfo("Surgery Service", "We offer a range of surgeries performed by experienced surgeons.")

    def book_appointment(self):
        self.select_doctor = self.cb6.get()
        self.pname = self.txt2.get()
        self.dob = self.date_entry.get()
        self.gender = self.cb1.get()
        self.mobile = self.txt3.get()
        self.city = self.cb2.get()
        self.newp = self.cb3.get()
        self.date = self.date_entry1.get()
        self.time = self.cb4.get()
        self.service = self.cb5.get()
        self.email=self.txt1.get()
        self.d_id = self.getDoctorId(self.select_doctor)

        if len(self.pname) == 0 or  len(self.dob) == 0 or len(self.gender) == 0 or len(self.mobile) == 0 or len(self.email)==0 or len(self.city) == 0 or len(self.newp) == 0 or len(self.date) == 0 or len(self.time) == 0 or len(self.service) == 0:
            msg.showerror("Error", "Please enter all required fields")
        else:
             if len(self.mobile) == 10 and self.mobile.isdigit():
                q=f"insert into appoint values(null, '{self.pname}','{self.dob}','{self.gender}','{self.mobile}','{self.email}','{self.city}','{self.newp}','{self.date}','{self.time}','{self.service}','Pending' ,'Pending','{self.d_id}')"
                self.cr.execute(q)
                self.conn.commit()
                msg.showinfo("Appointment Booked", f"Appointment for {self.pname} has been booked for {self.service}.",parent=self.root)
                self.root.destroy()
             else:
                  msg.showerror(title='Error', message='Enter a valid Contact', parent=self.root)

    def getdoctor(self):
        q = f"select * from doctor"
        self.cr.execute(q)
        result = self.cr.fetchall()
        list = []
        for i in result:
            list.append(i[1])
        return list

    def getDoctorId(self, name):
        self.name = name
        q = f"select * from doctor where name='{self.name}'"
        self.cr.execute(q)
        result = self.cr.fetchall()
        print(result)
        list = []
        for i in result:
            list.append(i[0])
        return list[0]
# obj=Register()
