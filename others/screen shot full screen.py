#programm to take screen shot
import pyscreenshot

#to capture the screen
image = pyscreenshot.grab()

#to display the captured screenshot
image.show()

#to save the image

image.save("First screen shot.png")