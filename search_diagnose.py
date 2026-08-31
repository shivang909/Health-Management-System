from tkinter import *  # hid =821515
import tkinter.messagebox as msg
from tkinter import ttk                   #-------where to join doctor details
from connection import getconnection
import tkinter
import os
from PIL import ImageTk, Image
from tkcalendar import DateEntry
import webbrowser
from datetime import date, datetime

class Doctordashboard:
    def __init__(self,doctorDetails):
        self.doctorData = doctorDetails
        print(self.doctorData)
        self.d_id = self.doctorData[0]
        self.root = tkinter.Toplevel()
        self.root.title("HEALTH CARE HOSPITAL || SEARCH PATIENT")
        self.root.state('zoomed')
        self.maincolor = "white"
        self.seccolor = "azure"
        self.textcolor = "black"
        self.font = ('Times New Roman', 14, 'bold')
        self.con = getconnection()
        self.cr = self.con.cursor()

        self.root.configure(bg=self.seccolor)
        self.mainlb = Label(self.root, text=f"Search Patient", font=('Times New Roman', 35, 'bold'),
                            bg=self.seccolor,
                            foreground=self.textcolor)
        self.mainlb.pack(pady=2)

        width = int(self.root.winfo_screenwidth())
        height = int(self.root.winfo_screenheight())

        self.frame2 = Frame(self.root, width=width // 1, height=height // 7, bg="white")
        self.frame2.pack(fill='x', pady=6)
        self.frame3 = Frame(self.root, width=width // 1, height=height // 7, bg="white")
        self.frame3.pack(fill='x', pady=6)
        self.frame4 = Frame(self.root, width=width // 1, height=height // 7, bg="white")
        self.frame4.pack(fill='both', expand=True, pady=6)

        self.lb4 = Label(self.frame2, text="Enter Health ID ", font=self.font, bg="green",fg="white")
        self.lb4.grid(row=0, column=0, padx=5, pady=5)
        self.txt4 = Entry(self.frame2, font=self.font, bg="white", width=20,relief=SOLID,bd=2)
        self.txt4.grid(row=0, column=1, padx=10, pady=5)

        self.btn = Button(self.frame2, text="Search ", font=('Times New Roman', 14, 'bold'), width=9, bg=self.seccolor,
                          background='royalblue', foreground='white', relief=RAISED, command=self.search)
        self.btn.grid(row=0, column=2, padx=10, pady=5)

        self.btn = Button(self.frame2, text="Diagnose ", font=('Times New Roman', 14, 'bold'), width=9,
                          bg='royalblue', foreground='white', relief=RAISED, command=self.openDiagnose)
        self.btn.grid(row=0, column=3, padx=10, pady=5)

        self.frm3_left = Frame(self.frame3, bg="white")
        self.frm3_left.grid(row=0, column=0, padx=10, pady=10, sticky=W)

        self.left_logo_path = "logo0.png"
        if os.path.exists(self.left_logo_path):
            logoImage = ImageTk.PhotoImage(Image.open(self.left_logo_path).resize((250, 250)))
            logoLabel = ttk.Label(self.frm3_left, image=logoImage)
            logoLabel.image = logoImage
            logoLabel.grid(row=0, column=0, padx=10, pady=10, sticky=W)
        else:
            left_logo_label = Label(self.frm3_left, text="Logo Missing", bg=self.seccolor, fg="white")
            left_logo_label.grid(row=0, column=0, padx=10, pady=10, sticky=W)

        self.frm3_right = Frame(self.frame3, bg='white')
        self.frm3_right.grid(row=0, column=1, padx=10, pady=10, sticky=N)

        self.lb_name = Label(self.frm3_right, text="Name: ", font=self.font, bg="white", fg='black')
        self.lb_name.grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.txt_name = Label(self.frm3_right, font=self.font, bg="white", width=30)
        self.txt_name.grid(row=0, column=1, padx=5, pady=5, sticky='w')

        self.lb_name = Label(self.frm3_right, text="Father Name: ", font=self.font, bg="white",fg='black')
        self.lb_name.grid(row=1, column=0, padx=5, pady=5, sticky='e')
        self.f_name = Label(self.frm3_right, font=self.font, bg="white", width=30)
        self.f_name.grid(row=1, column=1, padx=5, pady=5, sticky='w')

        self.lb_email = Label(self.frm3_right, text="Email: ", font=self.font, bg="white", fg='black')
        self.lb_email.grid(row=2, column=0, padx=5, pady=5, sticky='e')
        self.txt_email = Label(self.frm3_right, font=self.font, bg="white", width=30)
        self.txt_email.grid(row=2, column=1, padx=10, pady=5, sticky='w')

        self.lb_mobile = Label(self.frm3_right, text="Mobile: ", font=self.font, bg="white", fg='black')
        self.lb_mobile.grid(row=3, column=0, padx=5, pady=5, sticky='e')
        self.txt_mobile = Label(self.frm3_right, font=self.font, bg="white", width=30)
        self.txt_mobile.grid(row=3, column=1, padx=10, pady=5, sticky='w')

        self.lb_aadhar = Label(self.frm3_right, text="Aadhar Card: ", font=self.font, bg="white",fg='black')
        self.lb_aadhar.grid(row=4, column=0, padx=5, pady=5, sticky='e')
        self.txt_aadhar = Label(self.frm3_right, font=self.font, bg="white", width=30)
        self.txt_aadhar.grid(row=4, column=1, padx=10, pady=5, sticky='w')

        self.lb_gender = Label(self.frm3_right, text="Gender: ", font=self.font, bg="white",fg='black')
        self.lb_gender.grid(row=5, column=0, padx=5, pady=5, sticky='e')
        self.txt_gender = Label(self.frm3_right, font=self.font, bg="white", width=30)
        self.txt_gender.grid(row=5, column=1, padx=10, pady=5, sticky='w')

        self.create_treeview()

        # self.total_frame = Frame(self.root, width=width // 1, height=height // 7, bg=self.seccolor)
        # self.total_frame.pack(fill='x', side=BOTTOM, pady=5)
        # self.total_frame.grid_propagate(0)
        #
        # self.Diagonse = Button(self.total_frame, text="Diagnose", font=self.font, width=8, bg=self.seccolor,
        #                        foreground=self.textcolor, relief=RAISED, command=self.openDiagnose)
        # self.Diagonse.pack(side=RIGHT, anchor=E, padx=10, pady=10)
        self.root.mainloop()

    # def extract_health_id(self, qr_code_data):
    #     try:
    #         lines = qr_code_data.split('\n')
    #         for line in lines:
    #             if "Your Health National Id" in line:
    #                 print(line.split(":")[1].strip())
    #                 return line.split(":")[1].strip()
    #
    #     except Exception as e:
    #         msg.showerror("Error", f"Failed to extract Health National Id: {e}")
    #     return None

    # def validate_qr_code(self, health_id):
    #     pdf_file_path = f'PDF/{health_id}.pdf'
    #     if os.path.exists(pdf_file_path):
    #         return True
    #     else:
    #         msg.showerror("Error", "Invalid QR code or Health ID not found.")
    #         return False

    def openDiagnose(self):
        health_id = self.txt4.get()
        if not health_id:
            msg.showwarning("Warning", "Please enter a Unique Health Id", parent=self.root)
            return

        query = f"SELECT * FROM add_patient WHERE health_id = '{health_id}'"
        self.cr.execute(query)
        data = self.cr.fetchone()
        print(data)
        self.root1 = Toplevel()
        self.root1.title("HEALTH CARE HOSPITAL || DIAGNOSE PATIENT")
        self.root1.state("zoomed")
        self.font = ("Times New Roman", 20, 'bold')
        self.font2 = ("Times New Roman", 18,)
        self.root1['background'] = 'azure'
        self.bg_color = "white"
        self.sec_color = "white"
        self.text_color = "black"
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        image = Image.open("patient_dash.jpg")
        image = image.resize((380, 150))
        photo = ImageTk.PhotoImage(image)
        self.mainLabel = Label(self.root1, text="Diagnose Patient", font=('Times New Roman', 30, "bold"),bg='azure',fg=self.text_color)
        self.mainLabel.pack(pady=15)
        self.form = Frame(self.root1, bg=self.bg_color,relief=SOLID,bd=2)
        self.form.pack(pady=10)
        self.lb1 = Label(self.form, text=" Name : ", font=self.font, bg=self.bg_color, fg=self.text_color)
        self.lb1.grid(row=0, column=0, padx=10, pady=10,sticky=W)
        self.t1 = Entry(self.form, width=25, font=self.font2, bg=self.sec_color)
        self.t1.grid(row=0, column=1, padx=10,sticky=W)
        self.t1.insert(0, data[1])
        self.t1.configure(state="readonly")
        self.lb2 = Label(self.form, text=" Date of Birth : ", font=self.font, bg=self.bg_color, fg=self.text_color)
        self.lb2.grid(row=1, column=0, padx=10, pady=10, sticky=W)
        self.t2 = DateEntry(self.form, width=23, font=self.font2,state="readonly",date_pattern="dd/mm/yyyy",readonlybackground=self.sec_color,disabledforeground="black")
        self.t2.grid(row=1, column=1, padx=10, sticky=W)
        self.lb3 = Label(self.form, text=" Disease : ", font=self.font, bg=self.bg_color, fg=self.text_color)
        self.lb3.grid(row=2, column=0, padx=10, pady=10,sticky=W)
        self.t3 = Entry(self.form, width=25, font=self.font2, bg=self.sec_color)
        self.t3.grid(row=2, column=1, padx=10,sticky=W)
        self.lb4 = Label(self.form, text=" Treatment  : ", font=self.font, bg=self.bg_color, fg=self.text_color)
        self.lb4.grid(row=3, column=0, padx=10, pady=10,sticky=W)
        self.t4 = Text(self.form, width=25, font=self.font2, height=4, bg=self.sec_color)
        self.t4.grid(row=3, column=1, padx=10,sticky=W)
        self.l1 = Label(self.form, text=" Doctor Remarks  :", font=self.font, bg=self.bg_color, fg=self.text_color)
        self.l1.grid(row=5, column=0, padx=10, pady=10,sticky=W)
        self.c1 = Text(self.form, width=25, font=self.font2, height=4, bg=self.sec_color)
        self.c1.grid(row=5, column=1, padx=10, pady=10,sticky=W)
        self.btn = Button(self.root1, text="Submit", font=self.font, bg='royalblue', fg="white", width=8,command=self.submitData, activeforeground="white")
        self.btn.pack(pady=10)
        self.root.mainloop()

    def submitData(self):
        p_id = self.par_id
        d_id = self.d_id
        h_id = self.h_id
        dob = self.t2.get()
        current_date = date.today().strftime("%d-%m-%Y")
        current_time = datetime.now().strftime("%H:%M")
        disease = self.t3.get()
        treatment = self.t4.get("1.0", "end-1c")
        remarks = self.c1.get("1.0", "end-1c")

        if len(dob) == 0 or len(disease) == 0 or len(treatment) == 0 or len(remarks) == 0:
            msg.showwarning("Warning", "Please enter all fields.", parent=self.root)
        else:
            q=f"insert into diagnose_patient values (null,'{self.par_id}',{h_id},'{d_id}','{dob}','{current_date}','{current_time}','{disease}','{treatment}','{remarks}')"
            self.cr.execute(q)
            self.conn.commit()
            msg.showinfo("Success", "Record added successfully", parent=self.root)
            self.reset()
            self.callDiagnoseData(h_id)

    def reset(self):
        self.t2.delete(0, 'end')
        self.t3.delete(0, 'end')
        self.t4.delete("1.0", "end-1c")
        self.c1.delete("1.0", "end-1c")

    def create_treeview(self):
        self.tree = ttk.Treeview(self.frame4,
                                 columns=("Patient Name", "d_name", "Disease", "Treatment", "Doctor Remarks", "Date")
                                 , show='headings')
        self.tree.heading("Patient Name", text="Patient Name ")
        self.tree.heading("d_name", text="Doctor Name")
        self.tree.heading("Disease", text="Disease")
        self.tree.heading("Treatment", text="Treatment")
        self.tree.heading("Doctor Remarks", text="Doctor Remarks")

        self.tree.heading("Date", text="Date")

        for col in self.tree['columns']:
            self.tree.column(col, anchor='center', width=100)

        self.tree.pack(fill='both', expand=True, padx=10, pady=10)

        self.tree.bind("<Double-1>", self.openWindow)

        self.style = ttk.Style()
        self.style.configure('Treeview.Heading', font=('Lato', 14, 'bold'), foreground='black')
        self.style.configure('Treeview', font=self.font, rowheight=40)

    def openWindow(self, e):

        row = self.tree.selection()
        row_id = row[0]
        items = self.tree.item(row_id)
        data = items['values']
        self.bg_color = "white"
        self.sec_color = "blue"
        self.text_color = "black"
        self.root1 = Toplevel()
        self.root1.state('zoomed')
        self.root1.title('Patient Treatment Window')
        self.root1['background'] = 'azure'
        self.mainLabel1 = Label(self.root1, text="Patient Treatment ", font=('Times New Roman',35, 'bold'),bg='azure')
        self.mainLabel1.pack(pady=10, padx=10)
        self.updateForm = Frame(self.root1, bg=self.bg_color)
        self.updateForm.pack(pady=10, padx=10)
        font = ('Times New Roman', 17, 'bold')
        self.lb1 = Label(self.updateForm, text="Disease : ", font=font, bg=self.bg_color, fg=self.text_color)
        self.txt1 = Text(self.updateForm, font=font, width=90, height=5)
        self.lb1.grid(row=0, column=0, padx=10, pady=10)
        self.txt1.grid(row=0, column=1, padx=10, pady=10)
        self.txt1.insert("1.0", data[2])
        self.txt1.configure(state='disabled')
        self.lb2 = Label(self.updateForm, text="Treatment :", font=font, bg=self.bg_color, fg=self.text_color)
        self.txt2 = Text(self.updateForm, font=font, width=90, height=5)
        self.lb2.grid(row=1, column=0, padx=10, pady=10)
        self.txt2.grid(row=1, column=1, padx=10, pady=10)
        self.txt2.insert("1.0", data[3])
        self.txt2.configure(state='disabled')
        self.lb3 = Label(self.updateForm, text="Doctor Remarks :", font=font, bg=self.bg_color, fg=self.text_color)
        self.txt3 = Text(self.updateForm, font=font, width=90, height=5)
        self.lb3.grid(row=2, column=0, padx=10, pady=10)
        self.txt3.grid(row=2, column=1, padx=10, pady=10)
        self.txt3.insert("1.0", data[4])
        self.txt3.configure(state='disabled')

    def search(self):
        health_id = self.txt4.get()
        if not health_id:
            msg.showwarning("Warning", "Please enter a Unique Health Id", parent=self.root)
            return

        query = f"SELECT * FROM add_patient WHERE health_id = '{health_id}'"
        self.cr.execute(query)
        data = self.cr.fetchone()
        if data:
            id, name, email, mobile, f_name, m_name, aadhar, address,gender, password, health_id = data
            self.par_id = id
            self.h_id = health_id
            self.p_name = name
            self.txt_name.config(text=name)
            self.f_name.config(text=f_name)
            self.txt_email.config(text=email)
            self.txt_mobile.config(text=mobile)
            self.txt_aadhar.config(text=aadhar)
            self.txt_gender.config(text=gender)
            self.callDiagnoseData(health_id)

        else:
            msg.showwarning("Warning", "Patient not found", parent=self.root)
            self.clear_patient_info()

    def callDiagnoseData(self, id):
        health_id = id
        q1 = f"""
        SELECT p.name, d.name, dp.disease, dp.treatment, dp.doctor_remarks, dp.current_date
        FROM diagnose_patient dp
        JOIN add_patient p ON dp.p_id = p.id
        JOIN doctor d ON dp.d_id = d.id
        WHERE dp.h_id = '{health_id}'
        """
        self.cr.execute(q1)
        data = self.cr.fetchall()
        for row in self.tree.get_children():
            self.tree.delete(row)
        for i in range(len(data)):
            self.tree.insert('', index=i, values=data[i])

    def clear_patient_info(self):
        self.txt_name.config(text="")
        self.f_name.config(text="")
        self.txt_email.config(text="")
        self.txt_mobile.config(text="")
        self.txt_aadhar.config(text="")
        self.txt_gender.config(text="")


#obj=Doctordashboard()

