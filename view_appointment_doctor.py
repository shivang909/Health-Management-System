from tkinter import *
import tkinter.ttk as ttk
import tkinter.messagebox as msg
from connection import getconnection
from tkcalendar import DateEntry
from datetime import datetime, timedelta
import send_email

class Main():
    def __init__(self,id):
        self.id = id
        self.root = Tk()
        self.root.state('zoomed')
        self.root.title('HEALTH CARE HOSPITAL || VIEW APPOINTMENTS')
        self.root.configure(background='azure')
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        self.font = ('Times New Roman', 14, 'bold')
        self.maincolor = 'WHITE'
        self.seccolor = 'BLUE'
        self.textcolor = 'BLACK'
        self.mainLabel = Label(self.root, text="VIEW APPOINTMENTS", font=('Times New Roman',35,'bold'),bg="azure")
        self.mainLabel.pack(side=TOP, pady=15)
        self.Formframe = Frame(self.root)
        self.Formframe.pack(pady=3)
        self.lb1 = Label(self.Formframe, text="Enter Name / Email / City:", font=('Times New Roman', 25, 'bold'),
                         foreground=self.textcolor, justify='left')
        self.lb1.grid(row=0, column=0, padx=20, pady=20, sticky=W)
        self.txt1 = Entry(self.Formframe, font=self.font, width=35, justify='left', relief=SOLID, bd=2, bg="white",
                          foreground=self.textcolor)
        self.txt1.grid(row=0, column=1, pady=2, padx=2)
        self.btn1 = Button(self.Formframe, text='Search', font=('Arial', 13, 'bold'), bg='royalblue',
                           foreground='white', command=self.search, width=8)
        self.btn1.grid(row=0, column=2, pady=2, padx=2)
        self.btn2 = Button(self.Formframe, text='Refresh', font=('Arial', 13, 'bold'), bg='royalblue',
                           foreground='white', command=self.refresh, width=8)
        self.btn2.grid(row=0, column=3, pady=2, padx=2)
        table_frame = Frame(self.root)
        table_frame.pack(expand=True, fill='both', padx=20, pady=20)
        v_scrollbar = Scrollbar(table_frame, orient=VERTICAL)
        h_scrollbar = Scrollbar(table_frame, orient=HORIZONTAL)
        self.table = ttk.Treeview(table_frame, columns=['id', 'pname','dob','gender','mobile','email','city','newp','date','time','service','status','remarks' ],yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        v_scrollbar.config(command=self.table.yview)
        h_scrollbar.config(command=self.table.xview)
        self.table.heading('id', text='ID')
        self.table.column('id', width=50, anchor='w', stretch=True)
        self.table.heading('pname', text='Name')
        self.table.column('pname', width=150, anchor='w', stretch=True)
        self.table.heading('dob', text='DOB')
        self.table.column('dob', width=100, anchor='w', stretch=True)
        self.table.heading('gender', text='Gender')
        self.table.column('gender', width=130, anchor='w', stretch=True)
        self.table.heading('mobile', text='Mobile')
        self.table.column('mobile', width=120, anchor='w', stretch=True)
        self.table.heading('email', text='Email')
        self.table.column('email', width=190, anchor='w', stretch=True)
        self.table.heading('city', text='City')
        self.table.column('city', width=120, anchor='w', stretch=True)
        self.table.heading('newp', text='New Patient')
        self.table.column('newp', width=170, anchor='w', stretch=True)
        self.table.heading('date', text='Date')
        self.table.column('date', width=100, anchor='w', stretch=True)
        self.table.heading('time', text='Time')
        self.table.column('time', width=100, anchor='w', stretch=True)
        self.table.heading('service', text='Service')
        self.table.column('service', width=120, anchor='w', stretch=True)
        self.table.heading('status', text='Status')
        self.table.column('status', width=110, anchor='w', stretch=True)
        self.table.heading('remarks', text='Remarks')
        self.table.column('remarks', width=170, anchor='w', stretch=True)
        self.table['show'] = 'headings'
        self.table.bind("<Double-1>", self.updateWindow)
        self.table.grid(row=0, column=0, sticky='nsew')
        v_scrollbar.grid(row=0, column=1, sticky='ns')
        h_scrollbar.grid(row=1, column=0, sticky='ew')
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        style = ttk.Style()
        style.configure('Treeview', font=('Arial', 13), rowheight=50)
        style.configure('Treeview.Heading', font=('Arial', 20, 'bold'))
        self.getappointment()
        self.root.mainloop()

    def updateWindow(self,e):
        self.root1 = Tk()
        self.root1.state('zoomed')
        self.root1.title('HEALTH CARE HOSPITAL || MANAGE APPOINTMENTS')
        self.root1.configure(background='azure')
        self.font = ('Times New Roman', 20, 'bold')
        self.maincolor = 'WHITE'
        self.seccolor = 'BLUE'
        self.textcolor = 'BLACK'
        self.mainLabel = Label(self.root1, text='MANAGE APPOINTMENTS', font=('Times New Roman', 30, 'bold'),bg='azure')
        self.mainLabel.pack(pady=20, side=TOP)
        self.Formframe = Frame(self.root1,relief=SOLID,bd=2)
        self.Formframe.pack(pady=5)
        self.lb = Label(self.Formframe, text="ID:", font=self.font,)
        self.lb.grid(row=0, column=0, padx=4, pady=4,sticky='w')
        self.txt = Entry(self.Formframe, font=("Arial", 15,), width=30, relief=SOLID)
        self.txt.grid(row=0, column=1, padx=4, pady=4,sticky='w')
        self.lb1 = Label(self.Formframe, text="Patient Name:", font=self.font)
        self.lb1.grid(row=1, column=0, padx=4, pady=4,sticky='w')
        self.txt1 = Entry(self.Formframe, font=("Arial", 15,), width=30, relief=SOLID)
        self.txt1.grid(row=1, column=1, padx=4, pady=4,sticky='w')
        self.lb6 = Label(self.Formframe, text="Patient Email:", font=self.font)
        self.lb6.grid(row=2, column=0, padx=4, pady=4,sticky='w')
        self.txt3= Entry(self.Formframe, font=("Arial", 15,), width=30, relief=SOLID)
        self.txt3.grid(row=2, column=1, padx=4, pady=4,sticky='w')
        self.lb4 = Label(self.Formframe, text="Appointment Date:", font=self.font)
        self.lb4.grid(row=3, column=0, padx=4, pady=4,sticky='w')
        self.date_entry1 = DateEntry(self.Formframe, width=51, background='azure', foreground='black', relief=SOLID,date_pattern="dd/mm/yyyy")
        self.date_entry1.grid(row=3, column=1, padx=4, pady=4,sticky='w')
        name_label = Label(self.Formframe, text="Appointment Time:", font=self.font)
        name_label.grid(row=4, column=0, padx=4, pady=4,sticky='w')
        self.cb1 = ttk.Combobox(self.Formframe, width=51, values=self.generate_time_options(), state="readonly")
        self.cb1.grid(row=4, column=1, padx=4, pady=4,sticky='w')
        service_label = Label(self.Formframe, text="Service Required:", font=self.font)
        service_label.grid(row=5, column=0, padx=4, pady=4,sticky='w')
        self.cb2 = ttk.Combobox(self.Formframe, values=("Consultation", "Emergency", "Surgery",), state='readonly',width=28, font=("Arial", 15), style="ttk.Combobox.TCombobox")
        self.cb2.grid(row=5, column=1, pady=4, padx=4,sticky='w')
        service_label = Label(self.Formframe, text="Appointment Status:", font=self.font)
        service_label.grid(row=6, column=0, padx=4, pady=4,sticky='w')
        self.cb3 = ttk.Combobox(self.Formframe, values=("Confirmed", "Canceled"), state='readonly',width=28, font=("Arial", 15), style="ttk.Combobox.TCombobox")
        self.cb3.grid(row=6, column=1, pady=4, padx=4,sticky='w')
        service_label = Label(self.Formframe, text="Remarks:", font=self.font)
        service_label.grid(row=7, column=0, padx=4, pady=4,sticky='w')
        self.txt2 = Text(self.Formframe, font=("Arial", 15,), width=30,height=3, relief=SOLID)
        self.txt2.grid(row=7, column=1, padx=8, pady=8,sticky='w')
        self.btn = Button(self.root1, text='Update', font=('Arial', 15, 'bold'), bg='royalblue', foreground='white',command=self.update, width=8)
        self.btn.pack(pady=25)
        idTupple = self.table.selection()
        rowid = idTupple[0]
        rowdata = self.table.item(rowid)
        data = rowdata['values']
        self.txt.insert(0,data[0])
        self.txt.configure(state='readonly')
        self.txt1.insert(0,data[1])
        self.txt1.configure(state='readonly')
        self.txt3.insert(0, data[5])
        self.txt3.configure(state='readonly')
        self.date_entry1.set_date(data[8])
        self.cb1.set(data[9])
        self.cb2.set(data[10])
        self.cb2.configure(state='readonly')
        self.cb3.set(data[11])
        self.txt2.insert(1.0,data[12])

    def generate_time_options(self):
        time_options = []
        current_time = datetime.strptime("00:00", "%H:%M")
        for _ in range(96):
            time_options.append(current_time.strftime("%I:%M %p"))
            current_time += timedelta(minutes=15)
        return time_options

    def update(self):
        self.id=self.txt.get()
        self.pname=self.txt1.get()
        self.email=self.txt3.get()
        self.date=self.date_entry1.get()
        self.time =self.cb1.get()
        self.status=self.cb3.get()
        self.remarks=self.txt2.get(1.0, 1000.0)
        q = f"update appoint set time='{self.time}' , status='{self.status}' , remarks='{self.remarks}' where id='{self.id}'"
        self.cr.execute(q)
        self.conn.commit()
        message = "\n".join([
            "Dear Patient : {}".format(self.pname),
            "Email : {}".format(self.email),
            "",
            "Your Appointment on : {}".format(self.date),
            "At : {}".format(self.time),
            "Has been {}".format(self.status),
            "{}".format(self.remarks),
            "Thank you for choosing HEALTH CARE HOSPITAL :)",
            ])
        subject = "Appointment - Health Care Hospital"
        send_email.sendEmail(self.email, message, subject)
        msg.showinfo(title='Success', message='Appointment Updated!!', parent=self.root)
        self.root1.destroy()
        self.getappointment()
        self.root1.mainloop()

    def getappointment(self):
        q=f"select * from appoint where d_id='{self.id}'"
        self.cr.execute(q)
        result=self.cr.fetchall()
        for f in self.table.get_children():
            self.table.delete(f)
        count=0
        for i in result:
            self.table.insert('',count,values=i)
            count+=1

    def search(self):
        self.pname=self.txt1.get()
        self.email=self.txt1.get()
        self.city=self.txt1.get()
        q=f"select * from appoint where pname='{self.pname}' or email='{self.email}' or city='{self.city}'"
        self.cr.execute(q)
        result=self.cr.fetchall()
        if len(result)==0:
            msg.showerror("Error", "No Such Patient ",parent=self.root)
        else:
            for f in self.table.get_children():
                self.table.delete(f)
            count = 0
            for i in result:
                self.table.insert('', count, values=i)
                count += 1

    def refresh(self):
        self.txt1.delete(0, 'end')
        self.getappointment()

#obj=Main(1)