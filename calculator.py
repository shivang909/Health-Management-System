import tkinter as tk
import tkinter.ttk as ttk
import tkinter.messagebox as msg


class main:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator")
        self.root.configure(bg="lightblue")
        self.root.geometry("800x800")
        self.math=""
        self.e = tk.Entry(self.root, width=35, bd="10",font=("Arial",20))
        self.e.pack()
        self.fr = tk.Frame(self.root, bd="10", relief="sunken", bg="lightblue")
        self.fr.pack()
        self.b1 = tk.Button(self.fr, text="1", padx=30, pady=30,command=lambda:self.bclick(1))
        self.b1.grid(row=1, column=0, padx=10, pady=10)

        self.b2 = tk.Button(self.fr, text="2", padx=30, pady=30,command=lambda:self.bclick(2))
        self.b2.grid(row=1, column=1, padx=10, pady=10)

        self.b3 = tk.Button(self.fr, text="3", padx=30, pady=30,command=lambda:self.bclick(3))
        self.b3.grid(row=1, column=2, padx=10, pady=10)

        self.b4 = tk.Button(self.fr, text="4", padx=30, pady=30,command=lambda:self.bclick(4))
        self.b4.grid(row=2, column=0, padx=10, pady=10)

        self.b5 = tk.Button(self.fr, text="5", padx=30, pady=30,command=lambda:self.bclick(5))
        self.b5.grid(row=2, column=1, padx=10, pady=10)

        self.b6 = tk.Button(self.fr, text="6", padx=30, pady=30,command=lambda:self.bclick(6))
        self.b6.grid(row=2, column=2, padx=10, pady=10)

        self.b7 = tk.Button(self.fr, text="7", padx=30, pady=30,command=lambda:self.bclick(7))
        self.b7.grid(row=3, column=0, padx=10, pady=10)

        self.b8 = tk.Button(self.fr, text="8", padx=30, pady=30,command=lambda:self.bclick(8))
        self.b8.grid(row=3, column=1, padx=10, pady=10)

        self.b9 = tk.Button(self.fr, text="9", padx=30, pady=30,command=lambda:self.bclick(9))
        self.b9.grid(row=3, column=2, padx=10, pady=10)

        self.b10 = tk.Button(self.fr, text="+", padx=30, pady=30,command=self.add)
        self.b10.grid(row=4, column=1, padx=10, pady=10)

        self.b11 = tk.Button(self.fr, text="-", padx=30, pady=30,command=self.subt)
        self.b11.grid(row=4, column=2, padx=10, pady=10)

        self.b13 = tk.Button(self.fr, text="0", padx=30, pady=30, command=lambda: self.bclick(0))
        self.b13.grid(row=4, column=0, padx=10, pady=10)

        self.b12 = tk.Button(self.fr, text="*", padx=30, pady=30,command=self.multiply)
        self.b12.grid(row=5, column=0, padx=10, pady=10)

        self.b12 = tk.Button(self.fr, text="/", padx=30, pady=30, command=self.divide)
        self.b12.grid(row=5, column=1, padx=10, pady=10)

        self.b14 = tk.Button(self.fr, text="clear", padx=30, pady=30,command=self.clear)
        self.b14.grid(row=5, column=2, padx=10, pady=10)

        self.b15 = tk.Button(self.fr, text="result", padx=30, pady=30,command=self.res)
        self.b15.grid(row=6, column=1, padx=30, pady=10)

        self.root.mainloop()
    def bclick(self,number):
        #self.e.delete(0, tk.END)
        c=self.e.get()
        self.e.delete(0, tk.END)
        self.e.insert(0,str(c)+ str(number))
    def clear(self):
        self.e.delete(0, tk.END)

    def add(self):
        if self.e.get()=="":
            msg.showerror("Error","Please enter a number")
            return
        self.e.get()
        self.math="addition"
        self.ing=int(self.e.get())
        self.e.delete(0, tk.END)


    def res(self):
        if self.e.get()=="":
            msg.showerror("Error","Please enter a number")
        else:

            self.e.get()
            self.ing2=int(self.e.get())
            if(self.math=="addition"):
                self.e.delete(0, tk.END)
                self.e.insert(0, self.ing + self.ing2)
            elif(self.math=="subtraction"):
                self.e.delete(0, tk.END)
                self.e.insert(0, self.s1 - self.ing2)

            elif self.math=="multiply":
                self.e.delete(0, tk.END)
                self.e.insert(0, self.m * self.ing2)

            elif(self.math=="divide"):
                if self.ing2 == 0:
                    msg.showerror("Error","math error")
                    return
                else:
                    self.e.delete(0, tk.END)
                    self.e.insert(0, self.d / self.ing2)
            elif(self.math==""):
                msg.showerror("Error","Please choose an operation")

    def subt(self):
        if self.e.get()=="":
            msg.showerror("Error","Please enter a number")
            return
        self.s1=int(self.e.get())
        self.math="subtraction"
        self.e.delete(0, tk.END)
    def divide(self):
        if self.e.get()=="":
            msg.showerror("Error","Please enter a number")
            return
        self.e.get()
        self.math = "divide"
        self.d = int(self.e.get())
        self.e.delete(0, tk.END)
    def multiply(self):
        if self.e.get()=="":
            msg.showerror("Error","Please enter a number")
            return
        self.e.get()
        self.math = "multiply"
        self.m = int(self.e.get())
        self.e.delete(0, tk.END)



# ----------------------------------------
obj = main()