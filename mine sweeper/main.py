from tkinter import *
import configure
import new
import unit

root = Tk()
root.configure(bg='black')
root.geometry(f'{configure.WIDTH}x{configure.HEIGHT}')
root.title("MInesweeper by E.K")
root.resizable(False,False)  #making it not resizable

#creating a frame 
top_Frame = Frame(root, bg='#5D6D7E',
                  width = configure.WIDTH,
                  height= new.height_perct(25))
top_Frame.place(x=0,y=0)

game_title = Label(top_Frame, bg='#5D6D7E',fg='white', 
                   text = 'Minesweeper Game', font=('', 48))
game_title.place(x = new.width_perct(30), y= 0)


centre_Frame = Frame(root, bg='white', 
                     width=new.width_perct(75),
                     height= new.height_perct(75)
                     ).place(
                         x = new.width_perct(30),
                         y = new.height_perct(30))

root.mainloop()


