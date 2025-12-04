import requests
import xml.etree.ElementTree as ET

#url of news rse feed
RSS_FEED_URL = "http://www.hindustantimes.com/rss/topnews/rssfeed.xml"
def loadRss():
    #utility function to load rss feed
    #create HTTF requests response object
    resp = requests.get(RSS_FEED_URL)

    #return response content
    return resp.content
def parseXML(rss):
    #utility function to perse XMLformat rss feed
    #create element tree root object
    root = ET.fromstring(rss)

    #create empty list for news item
    newsitems = []

    #iterate news item
    for item in root.findall('./channel/item'):
        news = {}

        #iterate child element of item
        for child in item:

            #special cheking for namespace object content:media
            if child.tag == '{http://search.yahoo.com/mrss/}content':
                news['media'] = child.attrib['url']
            else:news[child.tag] = child.text.encode('utf8')
        newsitems.append(news)
    #return news items list
    return newsitems

def topstories():
   # main function to generate and return news items
   #load rss feed
   rss = loadRSS()

   #perse XML
   newsitems = parseXML(rss)
   return newsitems


