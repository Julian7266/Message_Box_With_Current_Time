import tkinter.messagebox
from tkinter import*
import time


class iMessager:

    def __init__(self,root):
        self.root = root
        space = " "
        self.root.title(200 * space + "Message Box")
        self.root.geometry("1360x750+0+0")
        self.root.config(bg="powder blue")
        
        MainFrame = Frame(self.root, bg ="cadet blue", bd=20, relief= RIDGE)
        MainFrame.grid()

        TitleFrame =Frame(MainFrame, bd=14, width=1350, height=100, padx=7, relief=RIDGE, bg="CadetBlue")
        TitleFrame.grid(row=0,column=0,columnspan=4, sticky=W)

        LeftMessageBox =Frame(MainFrame,bd=14, width=450,height=488, padx=5, relief=RIDGE,bg="cadet blue")
        LeftMessageBox.grid(row=1,column=0, sticky=W)

        MidMessageBox =Frame(MainFrame,bd=14, width=450,height=488, padx=5, relief=RIDGE)
        MidMessageBox.grid(row=1,column=1, sticky=W)

        RightMessageBox =Frame(MainFrame,bd=14, width=460,height=488, padx=5, relief=RIDGE,bg="cadet blue")
        RightMessageBox.grid(row=1,column=2, sticky=W)

        iDate = StringVar()
        iTime = StringVar()
        iDate.set(time.strftime("%d/%m/%Y"))
        iTime.set(time.strftime("%H:%M"))

        self.lblDate=Label(TitleFrame, font=('arial',30,'bold') ,pady=9,
          textvariable=iDate, bd=5,bg="Cadet Blue",fg="Cornsilk").grid(row=0,column=0)

        self.lblTitle=Label(TitleFrame, text="\tMessage Box System\t\t",font=('arial',30,'bold') ,pady=9,
                       bd=5,bg="Cadet Blue",fg="Cornsilk", justify=CENTER).grid(row=0,column=1, padx=28)

        self.lblTime=Label(TitleFrame, font=('arial',30,'bold') ,pady=9, textvariable=iTime,bd=5,bg="Cadet Blue",fg="Cornsilk").grid(row=0,column=2)


        def AskQuestion():
            tkinter.messagebox.askquestion("Message Box System","I Ask Question")

        def askRC():
            tkinter.messagebox.askretrycancel("Message Box System", "Confirm if you want to exit")

        def iExit():
            iExit = tkinter.messagebox.askyesno("Message Box System", "Confirm if you want to exit")
            if iExit > 0:
                root.destroy()
                return

        def showInformation():
            tkinter.messagebox.showinfo("Message Box System", "I show Detailed Information")

        def showErrorMessage():
            tkinter.messagebox.showerror("Message box systems", "I show error")

        def showwarning():
            tkinter.messagebox.showwarning("Message Box System", "I show Warnings ")

        self.btnaskquestion = Button(LeftMessageBox, padx=14, pady=7, bd=2, fg="black",font=('arial',16,'bold'),
        width=28,height=8,text="Show Ask Question",command=AskQuestion).grid(row=0,column=0)                     

        self.btnARCancel = Button(LeftMessageBox, padx=14, pady=7, bd=2, fg="Cornsilk",font=('arial',16,'bold'),
        width=28,height=8,bg="cadetblue",text="Show Ask Retry or Cancel",command=askRC).grid(row=1,column=0)

        self.btnError = Button(MidMessageBox, padx=14, pady=7, bd=2, fg="Cornsilk",font=('arial',16,'bold'),
        width=28,height=8,bg="cadetblue",text="Show Error Message",command=showErrorMessage).grid(row=0,column=0)

        self.btnWarning = Button(MidMessageBox, padx=14, pady=7, bd=2, fg="black",font=('arial',16,'bold'),
        width=28,height=8,text="Show Warning",command=showwarning).grid(row=1,column=0)

        self.btnInformation = Button(RightMessageBox, padx=14, pady=7, bd=2,fg="black",font=
                                     ('arial',16,'bold'),
        width=28,height=8,text="Show Information",command=showInformation).grid(row=0,column=0)

        self.btnExit = Button(RightMessageBox, padx=14, pady=7, bd=2, fg="Cornsilk",font=('arial',16,'bold'),
        width=28,height=8,bg="cadetblue",text="Exit",command=iExit).grid(row=1,column=0)


if __name__=='__main__':
    root = Tk()
    application = iMessager(root)
    root.mainloop()




  
    




    
    





                   
         






                        
                           
        

        
