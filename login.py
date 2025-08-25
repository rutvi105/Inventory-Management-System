from tkinter import *
from PIL import Image, ImageTk  # pip install pillow
from tkinter import messagebox
import sqlite3
import os
import email_pass
import time
from session import session
import smtplib  # pip install smtplib
from session import create_session, clear_session, read_session
import subprocess

class Login_System:
    def __init__(self, root):
        self.root = root
        self.root.title("Login System | Developed By CAIT")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#fafafa")

        self.otp = ''  # Initialize OTP

        # ========== Images ========== 
        self.phone_image = ImageTk.PhotoImage(file="Images/phone.png")
        self.lbl_Phone_image = Label(self.root, image=self.phone_image, bd=0).place(x=200, y=50)

        # ========== Login Frame ========== 
        self.employee_id = StringVar()
        self.password = StringVar()

        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        login_frame.place(x=650, y=90, width=350, height=460)

        title = Label(login_frame, text="Login System", font=("Elephant", 30, "bold"), bg="white").place(x=0, y=30, relwidth=1)

        lbl_user = Label(login_frame, text="Employee ID", font=("andalus", 15), bg="white", fg="#767171").place(x=50, y=100)
        txt_employee_id = Entry(login_frame, textvariable=self.employee_id, font=("times new roman", 15), bg="#ECECEC").place(x=50, y=140, width=250)

        lbl_pass = Label(login_frame, text="Password", font=("andalus", 15), bg="white", fg="#767171").place(x=50, y=200)
        txt_pass = Entry(login_frame, textvariable=self.password, show="*", font=("times new roman", 15), bg="#ECECEC").place(x=50, y=240, width=250)

        btn_login = Button(
            login_frame,
            text="Log In",
            command=self.login,  # Correctly call the login method here
            font=("Arial Rounded MT Bold", 15),
            bg="#00B0F0",
            activebackground="#00B0F0",
            fg="white",
            activeforeground="white",
            cursor="hand2",
        ).place(x=50, y=300, width=250, height=35)

        hr = Label(login_frame, bg="lightgray").place(x=50, y=370, width=250, height=2)
        or_ = Label(login_frame, text="OR", bg="white", fg="lightgray", font=("times new roman", 15, "bold")).place(x=150, y=355)

        btn_forget = Button(
            login_frame,
            text="Forget Password?",
            command=self.forget_window,
            font=("times new roman", 13),
            bg="white",
            fg="#00759E",
            bd=0,
            activebackground="white",
            activeforeground="#00759E",
        ).place(x=100, y=390)

        # ========== Frame 2 ========== 
        register_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        register_frame.place(x=650, y=570, width=350, height=60)

        lbl_reg = Label(register_frame, text="Welcome to Hari Om Electronics", font=("times new roman", 13), bg="white").place(x=0, y=20, relwidth=1)

        # ========== Favicon ========== 
        self.root.iconphoto(False, PhotoImage(file="Images/favicon.png"))

        # ========== Animation Images ========== 
        self.im1 = ImageTk.PhotoImage(file="images/im1.png")
        self.im2 = ImageTk.PhotoImage(file="images/im2.png")
        self.im3 = ImageTk.PhotoImage(file="images/im3.png")
        self.im = self.im1  # Initialize self.im here

        self.lbl_change_image = Label(self.root, bg="white")
        self.lbl_change_image.place(x=367, y=153, width=240, height=428)

        self.animate()  # Start the animation

    def animate(self):
        # Swap images for animation effect
        self.im, self.im1, self.im2, self.im3 = self.im1, self.im2, self.im3, self.im
        self.lbl_change_image.config(image=self.im)
        self.lbl_change_image.after(2000, self.animate)  # 2000ms delay for animation switch

    # ==================== Login ====================#
    def login(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.employee_id.get() == "" or self.password.get() == "":
                messagebox.showerror('Error', "All fields are required", parent=self.root)
            else:
                cur.execute("SELECT eid, utype FROM employee WHERE eid=? AND pass=?", (self.employee_id.get(), self.password.get()))
                user = cur.fetchone()
                if user is None:
                    messagebox.showerror('Error', "Invalid USERNAME/PASSWORD", parent=self.root)
                else:
                    session_data = {"eid": user[0], "utype": user[1]}  # Assuming `user[0]` is the employee ID, and `user[1]` is the user type
                    create_session(session_data)

                    # Log the login time in the audit table
                    self.log_login_time(user[0])

                    messagebox.showinfo("Login Successful", f"Welcome, {user[1]},{user[0]}") 
                    if user[1] == "Admin":
                        subprocess.Popen(["python", "dashboard.py"])  # Run the dashboard.py script
                    else:
                        subprocess.Popen(["python", "billing.py"])  # Run the billing.py script
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
        finally:
            con.close()

    def log_login_time(self, eid):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            login_time = time.strftime('%Y-%m-%d %H:%M:%S')  # Get the current timestamp
            cur.execute("INSERT INTO audit (eid, login_time) VALUES (?, ?)", (eid, login_time))
            con.commit()
        except Exception as ex:
            print(f"Error logging login time: {str(ex)}")
        finally:
            con.close()

    # ==================== Forget Password Window ====================#
    def forget_window(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.employee_id.get() == "":
                messagebox.showerror('Error', "Employee ID must be required", parent=self.root)
            else:
                cur.execute("SELECT email FROM employee WHERE eid=?", (self.employee_id.get(),))
                email = cur.fetchone()
                if email is None:
                    messagebox.showerror('Error', "Invalid Employee ID, try again", parent=self.root)
                else:
                    self.open_forget_window(email[0])
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)

    def open_forget_window(self, email):
        self.var_otp = StringVar()
        self.var_new_pass = StringVar()
        self.var_conf_pass = StringVar()
        chk = self.send_email(email)
        if chk == 'f':
            messagebox.showerror("Error", "Connection Error, try again", parent=self.root)
        else:
            self.forget_win = Toplevel(self.root)
            self.forget_win.title('RESET PASSWORD')
            self.forget_win.geometry('400x350+500+100')
            self.forget_win.focus_force()

            title = Label(self.forget_win, text='Reset Password', font=('goudy old style', 15, 'bold'), bg="#3f51b5", fg="white").pack(side=TOP, fill=X)
            lbl_reset = Label(self.forget_win, text="Enter OTP Sent on Registered Email", font=("times new roman", 15)).place(x=20, y=60)
            txt_reset = Entry(self.forget_win, textvariable=self.var_otp, font=("times new roman", 15), bg='lightyellow').place(x=20, y=100, width=250, height=30)
            self.btn_reset = Button(self.forget_win, text="SUBMIT", command=self.validate_otp, font=("times new roman", 15), bg='lightblue')
            self.btn_reset.place(x=280, y=100, width=100, height=30)

            lbl_new_pass = Label(self.forget_win, text="New Password", font=("times new roman", 15)).place(x=20, y=160)
            txt_new_pass = Entry(self.forget_win, textvariable=self.var_new_pass, font=("times new roman", 15), bg='lightyellow').place(x=20, y=190, width=250, height=30)

            lbl_c_pass = Label(self.forget_win, text="Confirm Password", font=("times new roman", 15)).place(x=20, y=225)
            txt_c_pass = Entry(self.forget_win, textvariable=self.var_conf_pass, font=("times new roman", 15), bg='lightyellow').place(x=20, y=255, width=250, height=30)

            self.btn_update = Button(self.forget_win, text="Update", state=DISABLED, command=self.update_password, font=("times new roman", 15), bg='lightblue')
            self.btn_update.place(x=150, y=300, width=100, height=30)

    def send_email(self, to_):
        try:
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.starttls()
            email_ = email_pass.email_
            pass_ = email_pass.pass_
            s.login(email_, pass_)
            self.otp = int(time.strftime("%H%S%M")) + int(time.strftime("%S"))
            subj = 'Hari Om Electronics - Reset Password OTP'
            msg = f'Dear User,\n\nYour OTP for password reset is {self.otp}.\n\nThanks,\nTeam'
            s.sendmail(email_, to_, f"Subject: {subj}\n\n{msg}")
            s.quit()
            return 's'
        except Exception as ex:
            print(f"Error: {str(ex)}")
            return 'f'

    def validate_otp(self):
        if int(self.otp) == int(self.var_otp.get()):
            self.btn_update.config(state=NORMAL)
            messagebox.showinfo("Success", "OTP verified successfully. Please update your password.", parent=self.forget_win)
        else:
            messagebox.showerror("Error", "Invalid OTP. Try again.", parent=self.forget_win)

    def update_password(self):
        if self.var_new_pass.get() == "" or self.var_conf_pass.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.forget_win)
        elif self.var_new_pass.get() != self.var_conf_pass.get():
            messagebox.showerror("Error", "Passwords do not match", parent=self.forget_win)
        else:
            try:
                con = sqlite3.connect(database=r'ims.db')
                cur = con.cursor()
                cur.execute("UPDATE employee SET pass=? WHERE eid=?", (self.var_new_pass.get(), self.employee_id.get()))
                con.commit()
                messagebox.showinfo("Success", "Password updated successfully.", parent=self.forget_win)
                self.forget_win.destroy()
            except Exception as ex:
                messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)

if __name__ == "__main__":
    root = Tk()
    obj = Login_System(root)
    root.mainloop()
