from config import EMAIL_ADDRESS, EMAIL_PASSWORD, SMTP_HOST, SMTP_PORT
import tkinter as tk
from tkinter import ttk
from PIL import ImageTk
import segno
import random
from connection import getconnection
import webbrowser
import os
from PIL import Image
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email import encoders
from fpdf import FPDF
from tkinter import messagebox as msg


class PatientDashboard:
    def __init__(self, patient_dashboard):
        print("patient_dashboard:- ", patient_dashboard)
        self.patient_dashboard = patient_dashboard
        self.root = tk.Toplevel()
        self.root.title("PATIENT HEALTH RECORD")
        self.root.state("zoomed")
        self.root.resizable(False, False)
        self.font = ("Times New Roman", 15, 'bold')
        self.conn = getconnection()
        self.cr = self.conn.cursor()

        self.main_bg_color = "#FFFFFF"
        self.section_bg_color = "#183F8B"

        self.root.config(bg=self.main_bg_color)

        # self.mainFrame = tk.Frame(self.root, bg=self.section_bg_color, relief=tk.SUNKEN, borderwidth=3)
        # self.mainFrame.pack()

        self.top_frame = tk.Frame(self.root, bg=self.section_bg_color)
        self.top_frame.pack(side=tk.TOP, fill=tk.X)

        self.top_frame.grid_columnconfigure(0, weight=1)
        self.top_frame.grid_columnconfigure(1, weight=1)
        self.top_frame.grid_columnconfigure(2, weight=1)

        self.left_logo_path = "mlogo.png"
        if os.path.exists(self.left_logo_path):
            logoImage = ImageTk.PhotoImage(Image.open("mlogo.png").resize((180, 180)))
            logoLabel = ttk.Label(self.top_frame, image=logoImage)

            logoLabel.image = logoImage

            logoLabel.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        else:

            left_logo_label = tk.Label(self.top_frame, text="Logo Missing", bg=self.section_bg_color, fg="white")
            left_logo_label.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        self.right_frame = tk.Frame(self.top_frame, bg=self.section_bg_color)
        self.right_frame.grid(row=0, column=2, padx=10, pady=10, sticky=tk.E)

        self.right_logo_path = "mlogo.png"
        if os.path.exists(self.right_logo_path):
            right_logo = ImageTk.PhotoImage(Image.open("mlogo.png").resize((150, 150)))
            logoLabel1 = ttk.Label(self.right_frame, image=right_logo)

            logoLabel1.image = right_logo

            logoLabel1.grid(row=0, column=1, sticky=tk.W)
        else:
            right_logo_label = tk.Label(self.right_frame, text="Logo Missing", bg=self.section_bg_color, fg="white")
            right_logo_label.pack()

        self.health_id = self.fetch_or_generate_health_id()
        print(self.health_id)
        patient_id_label = tk.Label(self.right_frame, text=f"Health ID: {self.health_id}", font=self.font,
                                    bg=self.section_bg_color, fg="white")
        # patient_id_label.grid(padx=10, pady=10)

        self.middle_frame = tk.Frame(self.root, bg=self.main_bg_color, borderwidth=7, width=400,
                                     height=300)

        self.middle_frame.pack(anchor="e", padx=30, pady=10, fill=tk.X)

        self.middle_frame.grid_columnconfigure(0, weight=1)
        self.middle_frame.grid_columnconfigure(1, weight=2)
        self.middle_frame.grid_columnconfigure(2, weight=1)

        self.user_photo_path = "ptn.jpg"
        if os.path.exists(self.user_photo_path):
            logoImage1 = ImageTk.PhotoImage(Image.open("ptn.jpg").resize((230, 240)))
            logoLabel = ttk.Label(self.middle_frame, image=logoImage1)

            logoLabel.image = logoImage1

            logoLabel.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        else:
            user_photo_label = tk.Label(self.middle_frame, text="Photo Missing", bg=self.main_bg_color,
                                        fg=self.section_bg_color)
            user_photo_label.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)

        details_frame = tk.Frame(self.middle_frame, bg=self.main_bg_color)
        details_frame.grid(row=0, column=1, padx=10, pady=10, sticky=tk.NW)

        patient_info = [
            self.patient_dashboard[1],
            f"Health ID Number: {self.health_id}",
            f"Patient Email: {self.patient_dashboard[2]}",
            f"Phone Number: {self.patient_dashboard[3]}",
            f"Gender: {self.patient_dashboard[8]}",
            f"Aadhar Card : {self.patient_dashboard[6]}"
        ]

        for info in patient_info:
            label = tk.Label(details_frame, text=info, font=self.font, bg=self.main_bg_color, fg=self.section_bg_color,
                             anchor='w')
            label.pack(anchor='w', pady=5)

        self.qr_code_label = tk.Label(self.middle_frame, bg=self.main_bg_color)
        self.qr_code_label.grid(row=0, column=2, padx=10, pady=10, sticky=tk.E)

        self.create_card()

        self.bFrame = tk.Frame(self.root, bg=self.main_bg_color)
        self.print_button = tk.Button(self.bFrame, text="Print", font=('Arial', 16, 'bold'),
                                      command=self.open_html_and_print, width=10,
                                      bg='green', fg="white",
                                      activeforeground="white")
        self.print_button.pack(pady=5, padx=5, anchor="e")
        self.send_email_button = tk.Button(self.bFrame, text="Send Email", font=('Arial', 16, 'bold'),
                                           command=self.send_report_button, width=10,
                                           bg='royalblue', fg="white",
                                           activeforeground="white")
        self.send_email_button.pack(pady=5, padx=5, anchor="e")
        self.bFrame.pack(anchor="e", padx=1, pady=1, fill=tk.X)
        self.root.mainloop()

    def fetch_or_generate_health_id(self):

        select_query = f"SELECT * FROM add_patient WHERE name = '{self.patient_dashboard[1]}' AND email ='{self.patient_dashboard[2]}' AND mobile = '{self.patient_dashboard[3]}'"
        self.cr.execute(select_query)
        result = self.cr.fetchone()
        print(result)

        if result is None:
            print("else")
            base_number = 1000
            self.health_id = base_number + random.randint(1, 9999)

            insert_query = f"update add_patient set health_id = '{self.health_id}' where id='{result[0]}'"
            self.cr.execute(insert_query)
            self.conn.commit()

            return self.health_id
        else:

            self.health_id = result[-1]
            return self.health_id

    def create_card(self):

        if self.health_id is None:
            raise ValueError("Health ID is None, cannot create QR code.")

        query = f"SELECT * FROM add_patient WHERE health_id = '{self.health_id}'"
        self.cr.execute(query)
        data = self.cr.fetchone()

        if not data:
            raise ValueError("No patient found with the given Health ID.")

        q1 = f"""
                    SELECT p.name, d.name, dp.disease, dp.treatment, dp.doctor_remarks, dp.current_date
                     FROM diagnose_patient dp
                     JOIN add_patient p ON dp.p_id = p.id
                     JOIN doctor d ON dp.d_id = d.id
                     WHERE dp.h_id = '{self.health_id}'
                 """
        self.cr.execute(q1)
        data1 = self.cr.fetchall()

        diagnosis_info = "\n".join([
            f"Disease: {i[2]}\nTreatment: {i[3]}\nDoctor Remarks: {i[4]}\nDate: {i[5]}"
            for i in data1
        ])

        qr_content = (
            f'''
                 Dear {data[1]},

            I hope this message finds you well.

            Patient Information:
            Name: {data[1]}
            Father Name: {data[4]}
            Mother Name: {data[5]}
            Your Email: {data[2]}
            Your Health National Id: {data[-1]}
            ''')

        qr = segno.make(qr_content)

        qr_dir = "Patient_QR"
        os.makedirs(qr_dir, exist_ok=True)

        img_file = os.path.join(qr_dir, f'{self.health_id}.card.png')
        qr.save(img_file, scale=5, light='white')

        print(f"QR saved to: {img_file}")

        logoImage = ImageTk.PhotoImage(Image.open(img_file).resize((160, 160)))

        logoLabel = ttk.Label(self.qr_code_label, image=logoImage)
        logoLabel.image = logoImage
        logoLabel.grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)

        self.qr_code_label.update_idletasks()

    def open_html_and_print(self):
        query = f"SELECT * FROM add_patient WHERE health_id = '{self.health_id}'"
        self.cr.execute(query)
        data = self.cr.fetchone()
        qr_code_path = os.path.join("Patient_QR", f"{self.health_id}.card.png")

        htmlcode = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Patient Card</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    margin: 0;
                    padding: 0;
                    background-color: #f4f4f4;
                    -webkit-print-color-adjust: exact;
                }}
                .header {{
                    background-color: #183F8B;
                    color: white;
                    padding: 15px;
                    text-align: center;
                    margin-bottom: 10px;
                }}
                .card {{
                    width: 700px;
                    margin: 20px auto;
                    padding: 20px;
                    border-radius: 8px;
                    background-color: #fff;
                    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
                    display: flex;
                    justify-content: flex-start;
                    align-items: center;
                    border: 2px solid #183F8B;
                    position: relative;
                    -webkit-print-color-adjust: exact;
                    page-break-inside: avoid;
                }}
                .title {{
                    position: absolute;
                    top: -20px;
                    left: 50%;
                    transform: translateX(-50%);
                    background-color: #183F8B;
                    color: white;
                    padding: 5px 15px;
                    border-radius: 5px;
                    font-size: 1.2em;
                    font-weight: bold;
                    -webkit-print-color-adjust: exact;
                }}
                .logo {{
                    margin-right: 20px;
                    flex-shrink: 0;
                }}
                .details {{
                    margin-left: 20px;
                }}
                .details p {{
                    margin: 8px 0;
                    font-size: 1.1em;
                    color: #000;
                    line-height: 1.4;
                }}
                .qr-code {{
                    margin-left: auto;
                    text-align: right;
                }}
                .print-button {{
                    margin: 20px;
                    padding: 10px 20px;
                    background-color: green;
                    color: white;
                    border: none;
                    border-radius: 4px;
                    cursor: pointer;
                }}
            </style>
        </head>
        <body>
            <div class="header">
                <h2>Patient Health Record</h2>
            </div>
            <div class="card">
                <span class="title">PATIENT REPORT</span>
                <div class="logo">
                    <img src="hms.avif" alt="Hospital Logo" width="170" height="170">
                </div>
                <div class="details">
                    <p><strong>Name:</strong> {data[1]}</p>
                    <p><strong>Father Name:</strong> {data[4]}</p>
                    <p><strong>Mother Name:</strong> {data[5]}</p>
                    <p><strong>Health ID Number:</strong> {data[-1]}</p>
                    <p><strong>Email:</strong> {data[2]}</p>
                </div>
                <div class="qr-code">
                    <img src="{qr_code_path}" alt="QR Code" width="150" height="150">
                </div>
            </div>
        </body>
        </html>
        """

        file_path = "patient_card.html"
        with open(file_path, "w") as file:
            file.write(htmlcode)
        webbrowser.open(f"file://{os.path.abspath(file_path)}")

    def send_Email(self):
        query = f"SELECT * FROM add_patient WHERE health_id = '{self.health_id}'"
        self.cr.execute(query)
        data = self.cr.fetchone()

        qr_code_file = f'Patient_QR/{self.health_id}.card.png'
        pdf_path = f'Patient_QR/{self.health_id}.pdf'

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=20)

        pdf.cell(200, 15, txt="PATIENT CARD", ln=True, align='C')
        pdf.ln(10)
        pdf.cell(200, 10, text="Patient Information", ln=True, align='L')
        pdf.cell(200, 10, text=f"Name: {data[1]}", ln=True)
        pdf.cell(200, 10, text=f"Father Name: {data[4]}", ln=True)
        pdf.cell(200, 10, text=f"Mother Name: {data[5]}", ln=True)
        pdf.cell(200, 10, text=f"Email: {data[2]}", ln=True)
        pdf.cell(200, 10, text=f"Health National ID: {data[-1]}", ln=True)
        pdf.ln(10)

        pdf.image(qr_code_file, x=130, y=35, w=60, h=60)
        pdf.output(pdf_path)

        email = data[2]
        subject = "Patient Card"
        message = f'''
            Dear {data[1]},

        I hope this message finds you well.
        Attached is your patient card with your QR code.
        Scan QR to see your patient card.

        Best regards,
        Your Health Management Team:
        HEALTH CARE HOSPITAL
        '''

        msg = MIMEMultipart()
        msg['From'] = f'Health Care Hospital <{EMAIL_ADDRESS}>'
        msg['To'] = email
        msg['Subject'] = subject
        msg.attach(MIMEText(message, 'plain'))

        with open(pdf_path, 'rb') as attachment:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(attachment.read())
        encoders.encode_base64(part)
        part.add_header('Content-Disposition', f'attachment; filename={os.path.basename(pdf_path)}')
        msg.attach(part)

        try:
            server = smtplib.SMTP(SMTP_HOST, SMTP_PORT)
            server.starttls()
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            response = server.sendmail(msg['From'], msg['To'], msg.as_string())
            server.quit()

            if not response:
                print("Email sent successfully!")
            else:
                print("Failed to send email. SMTP response:", response)

        except Exception as e:
            print(f"Error sending email: {e}")

    def send_report_button(self):
        try:
            self.send_Email()
            print("Email function executed.")
        except Exception as e:
            print(f"Error executing send_Email: {e}")


