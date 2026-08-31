from config import EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_HOST, SMTP_PORT
from send_email import sendEmail
import smtplib
from email.message import EmailMessage
import random
from tkinter import messagebox      # another syntax  import view admin in (command=viewadmin.demo20)
import tkinter as tk
import tkinter.ttk as ttk

import doctors_dashboard
from connection import getconnection, verifymobile, verifyemail
import patient_dashboard

class patient_login:
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.geometry("500x500")
        self.root.title("Patient Login")
        self.root.configure(bg="#FFECD1")
        self.primary = "#FFECD1"
        self.secondary = "#3D0C02"
        self.conn = getconnection()
        self.cr = self.conn.cursor()

        self.txt1 = tk.Label(self.root, text="Patient Login:", font=("arial", 20, "bold"), padx=30, pady=30, fg=self.secondary,bg=self.primary)

        self.frame = tk.Frame(self.root, bd=10, relief="sunken", bg=self.secondary)
        self.txt2 = tk.Label(self.frame, text="Enter Email:", font=("arial", 20,),bg=self.secondary,fg="white")
        self.e2 = tk.Entry(self.frame, font=("arial", 15))

        self.txt3 = tk.Label(self.frame, text="Enter Password:", font=("arial", 20),bg=self.secondary,fg="white")

        self.e3 = tk.Entry(self.frame, font=("arial", 15), show="*")

        self.txt2.grid(row=0, column=0, padx=10, pady=10)
        self.e2.grid(row=0, column=1, padx=10, pady=10)
        self.txt3.grid(row=1, column=0, padx=10, pady=10)
        self.e3.grid(row=1, column=1, padx=10, pady=10)

        self.bt1 = tk.Button(self.root, text="submit", font=("arial", 15), bg=self.secondary, fg="white",
                             command=self.adminlogin)
        self.bt2 = tk.Button(self.root, text="Forget Password", font=("Arial", 15), bg=self.secondary, fg="white",command=self.forgetpass)

        self.txt1.pack()
        self.frame.pack()
        self.bt1.pack(padx=10, pady=10)
        self.bt2.pack(padx=10, pady=10)

        self.root.mainloop()

    def adminlogin(self):
        email = self.e2.get()
        password = self.e3.get()
        if len(email) == 0 or len(password) == 0:
            messagebox.showerror("Error", "Please enter your email and password")

        else:
            if verifyemail(email) == True:
                s3 = f"SELECT * FROM add_patient WHERE password='{password}'  and email='{email}'"
                self.cr.execute(s3)
                self.conn.commit()
                result = self.cr.fetchall()
                print(result)
                if len(result) == 1:
                    messagebox.showinfo("Success", "User found")
                    patient_dashboard.patient_dash(result)

                else:
                    messagebox.showerror("Error", "User not found")
            else:
                messagebox.showwarning("Error", "Please enter correct email")

    def forgetpass(self):
        self.win = tk.Toplevel()
        self.win.title("Reset Password")
        self.win.geometry("400x350")
        self.win.configure(bg="#FBE3E1")

        self.l = tk.Label(self.win, text="Enter your registered Email:", bg="#FBE3E1", font=("Arial", 12)).pack(pady=10)
        self.email_entry = tk.Entry(self.win, font=("Arial", 14))
        self.email_entry.pack(pady=10)

        self.l2 = tk.Label(self.win, text="Enter OTP (sent on email):", bg="#FBE3E1", font=("Arial", 12)).pack(pady=10)
        self.otp_entry = tk.Entry(self.win, font=("Arial", 14))
        self.otp_entry.pack(pady=10)

        self.l3 = tk.Label(self.win, text="Enter New Password:", bg="#FBE3E1", font=("Arial", 12)).pack(pady=10)
        self.new_pass_entry = tk.Entry(self.win, font=("Arial", 14), show="*")
        self.new_pass_entry.pack(pady=10)

        self.b = tk.Button(self.win, text="Send OTP", font=("Arial", 12), command=self.send_otp, bg="#FDBCB4").pack(
            pady=5)
        self.b1 = tk.Button(self.win, text="Reset Password", font=("Arial", 12), command=self.reset_pass,
                            bg="#FDBCB4").pack(pady=10)

    def send_otp(self):
        email = self.email_entry.get()
        self.conn = getconnection()
        cr = self.conn.cursor()
        cr.execute(f"SELECT * FROM add_patient WHERE email='{email}'")
        result = cr.fetchone()
        if result:
            self.generated_otp = str(random.randint(100000, 999999))
            try:
                msg1 = EmailMessage()
                msg1['Subject'] = "Password Reset OTP"
                msg1['From'] = EMAIL_ADDRESS
                msg1['To'] = email
                msg1.set_content(f"Your OTP for password reset is: {self.generated_otp}")

                server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)  # Use App Password here
                server.send_message(msg1)
                server.quit()

                messagebox.showinfo("Success", "OTP sent to your email",parent=self.win)
            except Exception as e:
                messagebox.showerror("Error", f"Error sending email: {str(e)}",parent=self.win)
        else:
            messagebox.showerror("Error", "Email not found",parent=self.win)

    def reset_pass(self):
        new_pass = self.new_pass_entry.get()
        email = self.email_entry.get()
        conn = getconnection()
        cr = conn.cursor()
        if self.otp_entry.get() == self.generated_otp:
            new_pass = self.new_pass_entry.get()
            cr.execute(f"UPDATE add_patient SET password='{new_pass}' WHERE email='{email}'")
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Password updated successfully")
            self.win.destroy()
        else:
            messagebox.showerror("Error", "Incorrect OTP",parent=self.win)

# --------------------------------------
#obj=patient_login()