import time 
import notify2
from topnews import topstories

#path to notification window item
ICON_PATH = "put full path to icon image here"

#fetch news item
newsitems = topStories()

#initialise the d_bus connection
notify2.init("News Notifier")

#d bus connection is a way for apps to communicate with each other


#create notification object
n = notify2.Nptification(None, icon = ICON_PATH)

#set urgency level
n.set_urgency(notify2.URGENCY_NORMAL)

#SET TIME OUT FOR NOTIFICATION
n.set_timeout(10000)
#time in milliseconds
for newsitem in newsitems:
    #update notification data for notification object
    n.update(newsitem['title'],newsitem['description'])

    #show notifications on screen
    n.show()

    #short delay between notifications
    time.sleep(15)
    