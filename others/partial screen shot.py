#programm for partial screen shot

import pyscreenshot

image = pyscreenshot.grab(bbox=(10,10,500,500))
image.show()
image.save("screen shot 2.png")