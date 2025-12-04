import random  #code starts by importing the random module
words = ('which','there','theire','about','would','these','other','words',
         'could','write', 'first','water','after','where','right','three'
         'years','place','sound','great','again','still',)   #code creates a list of words

def isword(user_word,wordly_word):  #the list is split into spaces using the string '' and then
    for x in user_word:             #each space is replaced by a letter
        print(x,end='')
    print()
    #if alphabet in same position green
    #if alphabet present in word yellow
    #if alphabet not present black

    for i in range(len(user_word)):
        if user_word[i]== wordly_word[i]:
            print("????", end = "")
        elif user_word[i] in wordly_word:
            print("????", end = "")
        else :
            print(" ",end="")
        #if word present return true else return false
    if user_word == wordly_word:
        return 1
    else :
        return 0
        
import random
random_word = random.choice(words) #code randomly selects a secret word from words list 
print(random_word)                  #this word will be used as  input for the game later on
print("lets play wordie")
message,i = {0:"Marvelouse",1:"Excellent",2:"very good",3:"nice",4:"good",5:"ok"},6
while i >0:
    user_word= input("\nEnter word: ")  #code checks to see if the user has entered an alpha character
    if (len(user_word)==5 and user_word.isalpha()):   #a letter that appears in front of other letters
        i = i-1
        if isword(user_word,random_word):
            print("\n",message[i])
            break
        else:
            continue
    else:print("please enter a valid word")
else:
    print("End of game ,the correct word is; ", random_word)
    

