from tkinter import *
from PIL import ImageTk, Image

def forward(img_no):
    #global variable so that we can have the chance to acces and change the variable as neeeded
    global label
    global button_forward
    global button_back
    global button_exit
    label.grid_forget()

    #this is for clearing the screen so that our next image can pop up 
    label = label(image = List_image[image_no_1])
    #as the list is starting from o so we are subtracting one
    label.grid (row= 1 column = 0,colomnspan=3)
    button_for = Button(root,text='forward',command=lambda forward(img_no+1))
    #

root = Tk()
root.title('Image Viewer')
root.geometry("700x700")
#adding the images using the pillow module
image_no_1 = ImageTk.PhotoImage(Image.open('sample.png'))
image_no_2 = ImageTk.PhotoImage(Image.open('sample.png'))
image_no_3 = ImageTk.PhotoImage(Image.open('sample.png'))
image_no_4 = ImageTk.PhotoImage(Image.open('sample.png'))
#list of the images so that we traverse the list
List_image = [image_no_1,image_no_2,image_no_3,image_no_4]

label = Label(image = image_no_1)

#we have to show a box so that this line below is needed
label.grid(row=1,column = 0, columnspan=3)

#we will have three buttons back, forward and exit
button_back = Button(root, text='Back', command=back ,state=DISABLED)
button_exit = Button(root, text='Exit', command=root.quit )
button_forward = Button(root, text='Forward', command=lambda; forward(1))

#grid function is for placing the buttons in the frame
button_back.grid(row=5, column=0)
button_exit.grid(row=5, column=1)
button_forward.grid(row=5, column=2)



root.mainloop