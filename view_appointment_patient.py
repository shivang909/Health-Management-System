from tkinter import *
import tkinter.ttk as ttk
from connection import getconnection

class Main():
    def __init__(self,id):
        self.id=id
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
        self.id = self.id
        q = f"select * from appoint where pname='{self.id}'"
        self.cr.execute(q)
        result = self.cr.fetchall()
        for f in self.table.get_children():
            self.table.delete(f)
        count = 0
        for i in result:
            self.table.insert('', count, values=i)
            count += 1
