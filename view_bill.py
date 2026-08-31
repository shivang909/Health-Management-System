import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from connection import getconnection
import webbrowser
from tkcalendar import DateEntry

class Main():
    def __init__(self,id):
        self.root = Toplevel()
        self.root.state('zoomed')
        self.root.title('HEALTH CARE HOSPITAL || VIEW BILLS')
        self.root.config(bg='azure')
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        self.font = ('Times New Roman', 14, 'bold')
        self.maincolor = 'WHITE'
        self.seccolor = 'BLUE'
        self.textcolor = 'BLACK'
        self.mainLabel = Label(self.root, text='VIEW BILLS', font=('Arial', 40, 'bold'),bg='azure')
        self.mainLabel.pack(pady=7, side=TOP)
        self.Formframe = Frame(self.root)
        self.Formframe.pack(pady=3)
        self.lb1 = Label(self.Formframe, text="Enter Name / Email / Mobile:", font=('Times New Roman', 25, 'bold'),foreground=self.textcolor, justify='left')
        self.lb1.grid(row=0, column=0, padx=20, pady=20, sticky=W)
        self.txt1 = Entry(self.Formframe, font=self.font, width=35, justify='left', relief=SOLID, bd=2, bg="white",foreground=self.textcolor)
        self.txt1.grid(row=0, column=1, pady=2, padx=2)
        self.btn1 = Button(self.Formframe, text='Search', font=('Arial', 13, 'bold'), bg='royalblue',foreground='white', command=self.search, width=8)
        self.btn1.grid(row=0, column=2, pady=2, padx=2)
        self.btn2 = Button(self.Formframe, text='Refresh', font=('Arial', 13, 'bold'), bg='royalblue',foreground='white', command=self.refresh, width=8)
        self.btn2.grid(row=0, column=3, pady=2, padx=2)
        self.btn3 = Button(self.Formframe, text='Delete', font=('Arial', 13, 'bold'), bg='royalblue',foreground='white', command=self.delete, width=8)
        self.btn3.grid(row=0, column=4, pady=2, padx=2)
        table_frame = Frame(self.root)
        table_frame.pack(expand=True, fill='both', padx=20, pady=20)
        v_scrollbar = Scrollbar(table_frame, orient=VERTICAL)
        h_scrollbar = Scrollbar(table_frame, orient=HORIZONTAL)
        self.table = ttk.Treeview(table_frame,columns=['id', 'pname','name','age','phone','email','address','treatment','consultation_fee','room_charge','medication_charge','additional_charges','subtotal','tax','grand_total','bill_date','payment_method'], yscrollcommand=v_scrollbar.set,xscrollcommand=h_scrollbar.set)
        v_scrollbar.config(command=self.table.yview)
        h_scrollbar.config(command=self.table.xview)
        self.table.heading('id', text='ID')
        self.table.column('id', width=50, anchor='w', stretch=True)
        self.table.heading('pname', text='Patient Name')
        self.table.column('pname', width=150, anchor='w', stretch=True)
        self.table.heading('name', text='Doctor Name')
        self.table.column('name', width=150, anchor='w', stretch=True)
        self.table.heading('age', text='Age')
        self.table.column('age', width=45, anchor='w', stretch=True)
        self.table.heading('address', text='Address')
        self.table.column('address', width=150, anchor='w', stretch=True)
        self.table.heading('phone', text='Phone')
        self.table.column('phone', width=120, anchor='w', stretch=True)
        self.table.heading('email', text='Email')
        self.table.column('email', width=150, anchor='w', stretch=True)
        self.table.heading('treatment', text='Treatment')
        self.table.column('treatment', width=200, anchor='w', stretch=True)
        self.table.heading('consultation_fee', text='Consultation Fee')
        self.table.column('consultation_fee', width=170, anchor='w', stretch=True)
        self.table.heading('room_charge', text='Room Charge')
        self.table.column('room_charge', width=170, anchor='w', stretch=True)
        self.table.heading('medication_charge', text='Medication Charge')
        self.table.column('medication_charge', width=170, anchor='w', stretch=True)
        self.table.heading('additional_charges', text='Additional Charges')
        self.table.column('additional_charges', width=170, anchor='w', stretch=True)
        self.table.heading('subtotal', text='Subtotal')
        self.table.column('subtotal', width=90, anchor='w', stretch=True)
        self.table.heading('tax', text='Tax')
        self.table.column('tax', width=90, anchor='w', stretch=True)
        self.table.heading('grand_total', text='Grand Total')
        self.table.column('grand_total', width=120, anchor='w', stretch=True)
        self.table.heading('bill_date', text='Bill Date')
        self.table.column('bill_date', width=120, anchor='w', stretch=True)
        self.table.heading('payment_method', text='Payment Method')
        self.table.column('payment_method', width=100, anchor='w', stretch=True)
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
        self.getbill()
        self.root.mainloop()

    def updateWindow(self, e):
        idTupple = self.table.selection()
        rowid = idTupple[0]
        rowdata = self.table.item(rowid)
        actdata = rowdata['values']
        self.window = Tk()
        self.window.state('zoomed')
        self.window.title('HEALTH CARE HOSPITAL || VIEW BILL')
        self.window.config(bg='azure')
        self.mainLabel = Label(self.window, text='PRINT SECOND COPY OF BILL', font=('Arial', 25, 'bold'),bg='azure')
        self.mainLabel.pack(pady=5, side=TOP)
        self.frame_left = tk.Frame(self.window,bg="Azure",relief=SOLID,bd=2)
        self.frame_left.pack(pady=3)
        tk.Label(self.frame_left, text=" Patient ID:", font=("Arial", 14, 'bold'),bg='azure').grid(row=1, column=0, sticky='w')
        self.txt1 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt1.grid(row=1, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Patient Name:", font=("Arial", 14, 'bold'),bg='azure').grid(row=2, column=0, sticky='w')
        self.txt2 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt2.grid(row=2, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Patient Age:", font=("Arial", 14, 'bold'),bg='azure').grid(row=3, column=0, sticky='w')
        self.txt3 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt3.grid(row=3, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Phone Number:", font=("Arial", 14, 'bold'),bg='azure').grid(row=4, column=0, sticky='w')
        self.txt4 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt4.grid(row=4, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Email:", font=("Arial", 14, 'bold'),bg='azure').grid(row=5, column=0, sticky='w')
        self.txt5 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt5.grid(row=5, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Patient Address:", font=("Arial", 14, 'bold'),bg='azure').grid(row=6, column=0,sticky='w')
        self.txt6 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt6.grid(row=6, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text="Treatment:", font=("Arial", 14, 'bold'),bg='azure').grid(row=8, column=0, sticky='w')
        self.txt7 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt7.grid(row=8, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Consultation Fee (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=9, column=0,sticky='w')
        self.txt8 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt8.grid(row=9, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Room Charges (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=10, column=0,sticky='w')
        self.txt9 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt9.grid(row=10, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Medication Charges (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=11, column=0,sticky='w')
        self.txt10 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt10.grid(row=11, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Additional Charges (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=12, column=0,sticky='w')
        self.txt11 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt11.grid(row=12, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" SubTotal (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=13, column=0,sticky='w')
        self.txt12 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt12.grid(row=13, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Tax (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=14, column=0,sticky='w')
        self.txt13 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt13.grid(row=14, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Grand Total (₹):", font=("Arial", 14, 'bold'),bg='azure').grid(row=15, column=0,sticky='w')
        self.txt14 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt14.grid(row=15, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Bill Generate Date:", font=("Arial", 14, 'bold'),bg='azure').grid(row=7, column=0,sticky='w')
        self.txt15 = DateEntry(self.frame_left, width=33, background='azure', foreground='black',
                                     relief=SOLID, date_pattern="dd/mm/yyyy")
        self.txt15.grid(row=7, column=1, padx=2, pady=2)

        tk.Label(self.frame_left, text=" Payment Method:", font=("Arial", 14, 'bold'),bg='azure').grid(row=16, column=0,sticky='w')
        self.txt16 = tk.Entry(self.frame_left, font=("Arial", 14))
        self.txt16.grid(row=16, column=1, padx=5, pady=5, sticky='w')

        self.print_button = tk.Button(self.window, text="Print Bill", font=("Arial", 14, 'bold'), bg="royalblue",fg="white",command=self.print_bill, width=10)
        self.print_button.pack(pady=15)
        self.txt1.insert(0, actdata[0])
        self.txt1.configure(state="readonly")
        self.txt2.insert(0, actdata[1])
        self.txt2.configure(state="readonly")
        self.txt3.insert(0, actdata[2])
        self.txt3.configure(state="readonly")
        self.txt4.insert(0, actdata[3])
        self.txt4.configure(state="readonly")
        self.txt5.insert(0, actdata[4])
        self.txt5.configure(state="readonly")
        self.txt6.insert(0, actdata[5])
        self.txt6.configure(state="readonly")
        self.txt7.insert(0, actdata[6])
        self.txt7.configure(state="readonly")
        self.txt8.insert(0, actdata[7])
        self.txt8.configure(state="readonly")
        self.txt9.insert(0, actdata[8])
        self.txt9.configure(state="readonly")
        self.txt10.insert(0, actdata[9])
        self.txt10.configure(state="readonly")
        self.txt11.insert(0, actdata[10])
        self.txt11.configure(state="readonly")
        self.txt12.insert(0, actdata[11])
        self.txt12.configure(state="readonly")
        self.txt13.insert(0, actdata[12])
        self.txt13.configure(state="readonly")
        self.txt14.insert(0, actdata[13])
        self.txt14.configure(state="readonly")
        self.txt16.insert(0, actdata[15])
        self.txt16.configure(state="readonly")
        self.window.mainloop()

    def print_bill(self):
        bill_html = f'''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Hospital Bill</title>
            <style>
                body {{ font-family: Arial, sans-serif; font-size: 14px; }}
                .container {{ width: 100%; margin: 0 auto; padding: 20px; }}
                h2 {{ text-align: left; margin: 0; font-size: 26px; font-weight: bold; }}
                h3 {{ text-align: left; display: inline-block; font-size: 20px; margin: 15px 0; }}
                h4 {{ color: #333; }}
                table {{ width: 100%; border-collapse: collapse; }}
                th, td {{ padding: 8px; border: 1px solid #ddd; text-align: left; }}
                .total {{ font-weight: bold; }}
                .center {{ text-align: center; }}
                .highlight {{ background-color: #f0f0f0; padding: 5px; font-weight: bold; }}
                .logo {{ float: left; margin-right: 10px; }}
                .important {{ font-size: 16px; font-weight: bold; color: #007bff; }}
                .footer-highlight {{ font-size: 16px; font-weight: bold; color: green; margin-top: 20px; }}
                .header-info {{ margin-left: 200px; margin-top: 40px; margin-bottom: 40px; }}
                .patient-info {{ margin-left: 0; text-align: left; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <img src="./logo0.png" alt="Hospital Logo" width="180" height="160" class="logo">
                    <div class="header-info">
                        <h2>HEALTH CARE HOSPITAL</h2>
                        <h3>123 Health St, City, Country<br>Phone: 123-456-7890<br>Email: healthcare@gmail.com</h3>
                    </div>
                    <div class="patient-info">
                        <p>Date: {self.txt15.get()}</p>
                        <h4 class="important">Patient Information:</h4>
                        <p class="highlight">Name: {self.txt2.get()} <br> Age: {self.txt3.get()} <br> Phone: {self.txt4.get()} <br> Email: {self.txt5.get()} <br> Address: {self.txt6.get()} <br> Treatment: {self.txt7.get()}</p>
                    </div>
                </div>
                <hr>
                <table>
                    <tr><th>Description</th><th>Amount (₹)</th></tr>
                    <tr><td>Consultation Fee</td><td>₹{self.txt8.get()}</td></tr>
                    <tr><td>Room Charge</td><td>₹{self.txt9.get()}</td></tr>
                    <tr><td>Medication Charge</td><td>₹{self.txt10.get()}</td></tr>
                    <tr><td>Additional Charges</td><td>₹{self.txt11.get()}</td></tr>
                    <tr class="total"><td>Subtotal</td><td>₹{self.txt12.get()}</td></tr>
                    <tr><td>Tax (18%)</td><td>₹{self.txt13.get()}</td></tr>
                    <tr class="total"><td>Grand Total</td><td>₹{self.txt14.get()}</td></tr>
                </table>
                <hr>
                <p>Payment Method: {self.txt16.get()}</p>
                <hr>
                <h4 class="important">Terms & Conditions:</h4>
                <ul>
                    <li>The bill is subject to change based on further treatment.</li>
                    <li>Payments must be made within 30 days of issue.</li>
                </ul>
                <p class="footer-highlight center">Thank you for choosing HEALTH CARE HOSPITAL :)<br>Visit us again for your healthcare needs.</p>
            </div>
        </body>
        </html>
        '''
        try:
            with open("bill.html", "w", encoding="utf-8") as file:
                file.write(bill_html)
            webbrowser.open("bill.html")
            messagebox.showinfo("Success", "Bill printed successfully!", parent=self.window)
            self.window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while printing the bill: {str(e)}", parent=self.window)

    def getbill(self):
        q=f"SELECT bill.id,bill.pname,doctor.name,bill.age,bill.phone,bill.email,bill.address,bill.treatment,bill.consultation_fee,bill.room_charge,bill.medication_charge,bill.additional_charges,bill.subtotal,bill.tax,bill.grand_total,bill.bill_date,bill.payment_method FROM bill JOIN doctor ON bill.d_id = doctor.id";
        self.cr.execute(q)
        result = self.cr.fetchall()
        for f in self.table.get_children():
            self.table.delete(f)
        count = 0
        for i in result:
            self.table.insert('', count, values=i)
            count += 1

    def search(self):
        self.pname=self.txt1.get()
        self.email=self.txt1.get()
        self.phone=self.txt1.get()
        q=f"select * from bill where pname='{self.pname}' or email='{self.email}' or phone='{self.phone}'"
        self.cr.execute(q)
        result=self.cr.fetchall()
        if len(result)==0:
            messagebox.showerror("Error", "No Such Patient ",parent=self.root)
        else:
            for f in self.table.get_children():
                self.table.delete(f)
            count = 0
            for i in result:
                self.table.insert('', count, values=i)
                count += 1

    def delete(self):
        idTupple = self.table.selection()
        if len(idTupple) == 0:
            messagebox.showerror("Warning", "No row selected", parent=self.root)
        else:
            rowid = idTupple[0]
            rowdata = self.table.item(rowid)
            actdata = rowdata['values']
            id = actdata[0]
            q = f"delete from bill where id='{id}'"
            self.cr.execute(q)
            self.conn.commit()
            messagebox.showinfo("Success", "Bill Details Deleted Successfully",parent=self.root)
            self.getbill()

    def refresh(self):
        self.txt1.delete(0, 'end')
        self.getbill()

#obj=Main()