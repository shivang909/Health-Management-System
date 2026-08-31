import tkinter as tk
from tkinter import ttk
from connection import getconnection
import send_email
from tkinter import messagebox
from datetime import datetime

class Bill:
    def __init__(self,id):
        self.id=id
        self.window = tk.Toplevel()
        self.window.title("HEALTH CARE HOSPITAL || BILL GENERATOR")
        self.conn = getconnection()
        self.cr = self.conn.cursor()
        self.window.state('zoomed')

        self.frame_left = tk.Frame(self.window, relief=tk.SUNKEN, borderwidth=2)
        self.frame_left.grid(row=0, column=0, padx=50, pady=25, sticky="nsew")

        self.frame_right = tk.Frame(self.window)
        self.frame_right.grid(row=0, column=1, padx=25, pady=25, sticky="nsew")

        self.window.grid_rowconfigure(0, weight=1)
        self.window.grid_columnconfigure(0, weight=1)
        self.window.grid_columnconfigure(1, weight=2)

        self.hospital_label = tk.Label(self.frame_left,text="HEALTH CARE HOSPITAL\n123 Health St, City, Country\nPhone: 123-456-7890\nEmail: healthcare@gmail.com\nWeb: www.healthcarehospital.com",
                                  font=("Arial", 16, "bold"), fg="GREEN", anchor="center", justify="center")
        self.hospital_label.grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(self.frame_left, text=" Health ID:", font=("Arial", 14, 'bold')).grid(row=1, column=0, sticky='w')
        self.health_id = tk.Entry(self.frame_left, font=("Arial", 14))
        self.health_id.grid(row=1, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Patient Name:", font=("Arial", 14, 'bold')).grid(row=2, column=0, sticky='w')
        self.entry_name = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_name.grid(row=2, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Patient Age:", font=("Arial", 14, 'bold')).grid(row=3, column=0, sticky='w')
        self.entry_age = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_age.grid(row=3, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Phone Number:", font=("Arial", 14, 'bold')).grid(row=4, column=0, sticky='w')
        self.entry_phone = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_phone.grid(row=4, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Email:", font=("Arial", 14, 'bold')).grid(row=5, column=0, sticky='w')
        self.entry_email = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_email.grid(row=5, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Patient Address:", font=("Arial", 14, 'bold')).grid(row=6, column=0, sticky='w')
        self.entry_address = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_address.grid(row=6, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text="Treatment:", font=("Arial", 14, 'bold')).grid(row=7, column=0, sticky='w')
        self.entry_treatment = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_treatment.grid(row=7, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Consultation Fee (₹):", font=("Arial", 14, 'bold')).grid(row=8, column=0,sticky='w')
        self.entry_consultation_fee = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_consultation_fee.grid(row=8, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Room Charges (₹):", font=("Arial", 14, 'bold')).grid(row=9, column=0, sticky='w')
        self.entry_room_charge = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_room_charge.grid(row=9, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Medication Charges (₹):", font=("Arial", 14, 'bold')).grid(row=10, column=0,sticky='w')
        self.entry_medication_charge = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_medication_charge.grid(row=10, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Additional Charges (₹):", font=("Arial", 14, 'bold')).grid(row=11, column=0,sticky='w')
        self.entry_additional_charges = tk.Entry(self.frame_left, font=("Arial", 14))
        self.entry_additional_charges.grid(row=11, column=1, padx=5, pady=5, sticky='w')

        tk.Label(self.frame_left, text=" Payment Method:", font=("Arial", 14, 'bold')).grid(row=12, column=0, sticky='w')
        self.payment_method_combobox = ttk.Combobox(self.frame_left, font=("Arial", 13),
                                               values=["Cash", "Credit Card", "Debit Card", "UPI"], state="readonly",
                                               width=22)
        self.payment_method_combobox.grid(row=12, column=1, padx=5, pady=5, sticky='w')
        self.payment_method_combobox.set("Select payment method")

        self.generate_button = tk.Button(self.frame_left, text="Generate Bill", font=("Arial", 15, 'bold'), bg="green",fg="white",command=self.generate_bill)
        self.generate_button.grid(row=13, column=0, pady=10)

        self.print_button = tk.Button(self.frame_left, text="Print Bill", font=("Arial", 15, 'bold'), bg="royalblue", fg="white",command=self.print_bill, width=12)
        self.print_button.grid(row=13, column=1, pady=10)

        self.print_button = tk.Button(self.frame_left, text="Search", font=("Arial", 13, 'bold'), bg="royalblue",
                                      fg="white",
                                      command=self.search, width=7)
        self.print_button.grid(row=1, column=2, pady=5)

        self.bill_text_box = tk.Text(self.frame_right, width=63, height=39, font=("Courier", 11), wrap=tk.WORD, bd=2,
                                relief=tk.SUNKEN, borderwidth=2)
        self.bill_text_box.grid(row=0, column=0)


        self.window.mainloop()

    def generate_bill(self):
        self.name = self.entry_name.get()
        self.age = self.entry_age.get()
        self.phone = self.entry_phone.get()
        self.email = self.entry_email.get()
        self.address = self.entry_address.get()
        self.treatment = self.entry_treatment.get()
        self.payment_method = self.payment_method_combobox.get()

        try:
            self.consultation_fee = float(self.entry_consultation_fee.get())
            self.room_charge = float(self.entry_room_charge.get())
            self.medication_charge = float(self.entry_medication_charge.get())
            self.additional_charges = float(self.entry_additional_charges.get())
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric values for charges.",parent=self.window)
            return

        if not self.name or not self.age or not self.phone or not self.address or not self.treatment:
            messagebox.showerror("Input Error", "Please fill in all fields.",parent=self.window)
            return

        self.subtotal = self.consultation_fee + self.room_charge + self.medication_charge + self.additional_charges
        self.tax = self.subtotal * 0.18
        self.grand_total = self.subtotal + self.tax
        self.bill_date = datetime.now().strftime("%d/%m/%Y   %I:%M:%S %p")

        q = f"INSERT INTO bill VALUES (null, '{self.name}','{self.age}','{self.address}','{self.phone}','{self.email}' ,'{self.treatment}', '{self.consultation_fee}', '{self.room_charge}', '{self.medication_charge}', '{self.additional_charges}', '{self.subtotal}', '{self.tax}', '{self.grand_total}', '{self.bill_date}','{self.payment_method}','{self.id}' )"
        self.cr.execute(q)
        self.conn.commit()

        bill_text = f"""
                HEALTH CARE HOSPITAL
             123 Health St, City, Country
             Phone: 123-456-7890 
             Email: healthcare@gmail.com
             Web: www.healthcarehospital.com
        {"-" * 63}
        Date: {self.bill_date}

        Patient Information:
        Patient Name: {self.name}
        Patient Age: {self.age}
        Phone No: {self.phone}
        Email: {self.email}
        Patient Address: {self.address}
        Treatment: {self.treatment}
        {"-" * 63}
        Payment Method: {self.payment_method}
        Consultation Fee           : ₹{self.consultation_fee:.2f}
        Room Charge                : ₹{self.room_charge:.2f}
        Medication Charge          : ₹{self.medication_charge:.2f}
        Additional Charges         : ₹{self.additional_charges:.2f}
        Subtotal                   : ₹{self.subtotal:.2f}
        Tax (18%)                  : ₹{self.tax:.2f}
        Grand Total                : ₹{self.grand_total:.2f}
        {"-" * 63}
        Terms & Conditions:
        - The bill is subject to change based on further 
          treatments.
        - Payments must be made within 30 days of issue.

        Thank you for choosing HEALTH CARE HOSPITAL :)
        Visit us again for your healthcare needs.
        """
        self.bill_text_box.delete(1.0, tk.END)
        self.bill_text_box.insert(tk.END, bill_text)
        message = "\n".join([
            ""
            "Dear Patient : {}".format(self.name),
            "Age : {}".format(self.age),
            "Phone No : {}".format(self.phone),
            "Address : {}".format(self.address),
            "Treatment : {}".format(self.treatment),
            "",
            "Your bill has been generated on {}".format(self.bill_date),
            "",
            "Consultation Fee : ₹{}".format(self.consultation_fee),
            "Room Charge : ₹{}".format(self.room_charge),
            "Medication Charge : ₹{}".format(self.medication_charge),
            "Additional Charges : ₹{}".format(self.additional_charges),
            "Subtotal : ₹{}".format(self.subtotal),
            "Tax Included (18%) : ₹{}".format(self.tax),
            "Your Total Amount is : ₹{}".format(self.grand_total),
            "",
            "Payment Method : {}".format(self.payment_method),
            "",
            "Terms & Conditions:",
            "- The bill is subject to change based on further treatment",
            "- Payments must be made within 30 days of issue.",
            "",
            "Thank you for choosing HEALTH CARE HOSPITAL :)",
            "Visit us again for your healthcare needs"
        ])
        subject = "Hospital Bill - Health Care Hospital"
        send_email.sendEmail(self.email,message,subject)
        messagebox.showinfo("Bill Generated", "The bill has been generated successfully!", parent=self.window)

    def print_bill(self):
        import base64
        import os
        import webbrowser
        if not os.path.exists("ptn.jpg"):
            messagebox.showerror("Error", "Logo image not found!", parent=self.window)
            return
        try:
            with open("ptn.jpg", "rb") as image_file:
                encoded_string = base64.b64encode(image_file.read()).decode("utf-8")
        except Exception as e:
            messagebox.showerror("Error", f"Error loading logo image: {str(e)}", parent=self.window)
            return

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
                    <img src="data:image/png;base64,{encoded_string}" alt="Hospital Logo" width="180" height="130" class="logo">
                    <div class="header-info">
                        <h2>HEALTH CARE HOSPITAL</h2>
                        <h3>123 Health St, City, Country<br>Phone: 123-456-7890<br>Email: healthcare@gmail.com</h3>
                    </div>
                    <div class="patient-info">
                        <p>Date: {self.bill_date}</p>
                        <h4 class="important">Patient Information:</h4>
                        <p class="highlight">Name: {self.name} <br> Age: {self.email} <br> Phone: {self.phone} <br> Email: {self.email} <br> Address: {self.address} <br> Treatment: {self.treatment}</p>
                    </div>
                </div>
                <hr>
                <table>
                    <tr><th>Description</th><th>Amount (₹)</th></tr>
                    <tr><td>Consultation Fee</td><td>₹{self.consultation_fee}</td></tr>
                    <tr><td>Room Charge</td><td>₹{self.room_charge}</td></tr>
                    <tr><td>Medication Charge</td><td>₹{self.medication_charge}</td></tr>
                    <tr><td>Additional Charges</td><td>₹{self.additional_charges}</td></tr>
                    <tr class="total"><td>Subtotal</td><td>₹{self.subtotal}</td></tr>
                    <tr><td>Tax (18%)</td><td>₹{self.tax}</td></tr>
                    <tr class="total"><td>Grand Total</td><td>₹{self.grand_total}</td></tr>
                </table>
                <hr>
                <p>Payment Method: {self.payment_method}</p>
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
            messagebox.showinfo("Success", "Bill generated successfully!", parent=self.window)
            self.window.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while generating the bill: {str(e)}", parent=self.window)

    def search(self):
        health_id = self.health_id.get()
        h_id = int(health_id)
        s=f"select * from add_patient where health_id= {h_id}"
        self.cr.execute(s)
        result=self.cr.fetchall()
        if len(result)== 0:
            messagebox.showerror("Error", "No Health ID",parent=self.window)
        else:
            q = f"select * from add_patient where health_id='{h_id}'"
            self.cr.execute(q)
            self.add_patient = self.cr.fetchall()
            self.entry_name.insert(0, self.add_patient[0][1])
            self.entry_name.configure(state="readonly")
            self.entry_phone.insert(0, self.add_patient[0][3])
            self.entry_email.insert(0, self.add_patient[0][2])
            self.entry_address.insert(0, self.add_patient[0][7])
#obj=Bill(id)