from tkinter import *
import tkinter.ttk as ttk
from connection import getconnection

class Mains():
    def __init__(self,id):
        self.id=id
        print(self.id)
        self.root = Toplevel()
        self.root.state('zoomed')
        self.root.title('HEALTH CARE HOSPITAL || VIEW TREATMENT')
        self.root.configure(background='#FFECD1')
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        self.font = ('Times New Roman', 14, 'bold')
        self.maincolor = 'WHITE'
        self.seccolor = 'BLUE'
        self.textcolor = 'BLACK'
        self.mainLabel = Label(self.root, text="VIEW TREATMENT", font=('Times New Roman',35,'bold'),bg="#FFECD1")
        self.mainLabel.pack(side=TOP, pady=15)
        self.Formframe = Frame(self.root)
        self.Formframe.pack(pady=3)
        table_frame = Frame(self.root)
        table_frame.pack(expand=True, fill='both', padx=20, pady=20)
        v_scrollbar = Scrollbar(table_frame, orient=VERTICAL)
        h_scrollbar = Scrollbar(table_frame, orient=HORIZONTAL)
        self.table = ttk.Treeview(table_frame, columns=[ 'Patient name','Doctor name','Disease','Treatment','Remarks','Date',],yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        v_scrollbar.config(command=self.table.yview)
        h_scrollbar.config(command=self.table.xview)
        self.table.heading('Patient name', text='Patient Name')
        self.table.column('Patient name', width=150, anchor='w', stretch=True)
        self.table.heading('Doctor name', text='Doctor Name')
        self.table.column('Doctor name', width=100, anchor='w', stretch=True)
        self.table.heading('Disease', text='Disease')
        self.table.column('Disease', width=130, anchor='w', stretch=True)
        self.table.heading('Treatment', text='Treatment')
        self.table.column('Treatment', width=120, anchor='w', stretch=True)
        self.table.heading('Remarks', text='Remarks')
        self.table.column('Remarks', width=190, anchor='w', stretch=True)
        self.table.heading('Date', text='Date')
        self.table.column('Date', width=100, anchor='w', stretch=True)
        self.table['show'] = 'headings'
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

    def getappointment(self):
        q = f"select add_patient.name , doctor.name , diagnose_patient.disease,diagnose_patient.treatment,diagnose_patient.doctor_remarks,diagnose_patient.current_date from diagnose_patient join add_patient on diagnose_patient.p_id=add_patient.id join doctor on diagnose_patient.d_id=doctor.id WHERE diagnose_patient.d_id = '{self.id}'"
        self.cr.execute(q)
        result = self.cr.fetchall()
        for f in self.table.get_children():
            self.table.delete(f)
        count = 0
        for i in result:
            self.table.insert('', count, values=i)
            count += 1
