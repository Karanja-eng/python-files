#FLAMES

#function to remove common characters
#with theire respective occurances
def remove_match_char(list1, list2):
    for i in range(len(list1)):
        for j in range(len(list2)):

            #if common character is found 
            #remove thet character
            #and return list of concatinated list with true Flag
            if list1[i] == list2[j]:
                c = list1[i]

                #remove characters from the list
                list1.remove(c)
                list2.remove(c)

                #concatinating of two list element with *is act of border mark here
                list3 = list1 + ["*"] + list2

                #return the concatinated list with True flag
                return [list3, True]
            
    #no common character is found
    #return the concatinated list with False flag
    list3 = list1 + ["*"] + list2
    return [list3,False]

#Driver code
if __name__ == "__main__":
    # code starts by taking the first name
    p1 = input("player 1 name : ")

    #converte all letters to lower case
    p1 =p1.lower()

    #replace any space with empty string
    p1.replace(" ","")

    #make a list of letters or characters in player ones name
    p1_list = list(p1)

    #take 2nd name
    p2 = input("player 2 name : ") #taking player 2 name
    p2 = p2.lower() #converts all letters to lower case
    p2.replace(" ","") #replace empty spaces with empty string
    p2_list = list(p2)#make a list of letters in player 2's name

    #code sets proceed flag to True
    proceed = True

    #keep calling remove_match_char function
    # untill common characters is found or
    # keep looping untill proceed flag is True
    while proceed:
        #function calling and store return value
        #it calls the remove_match_char on each list
        #this function finds matching characters in both lista and removes them
        ret_list = remove_match_char(p1_list, p2_list)

        #take out concatinated list from return list
        con_list = ret_list[0]
        #if common characters are found then the ret_list[0]stores the index of"*" in it"

        #take out flag value from return list
        proceed = ret_list[1]
        #ret_list1 stores the flag value(True)

        #find the index of '*' / border mark
        star_index = con_list.index("*")
        #star_index stores the index of where that character was found
        #in p1 list or p2 list  depending on which list was used
        #list slicing perform
        #all characters before * store in pl_list
        pl_list = con_list[: star_index]

        #all characters after * store in p2_list
        p3_list = con_list[star_index]

    #count total remaining characters 
    count = len(p1_list) + len(p2_list)

    #list of FLAMES acronyms
    result = ("Friends", "Love", "Affection", "Marriage", "Enemy", "Siblings")
    
    #keep looping untill only one item is not remaining in the results list
    while len(result) > 1:
        #store that index value from
        #where we have to perform slicing
        split_index = (count % len(result) -1)

        #this step is for doing anti clockwise circular fashion counting
        if split_index >= 0:
            #list slicing
            right = result [split_index + 1:]
            left = result[: split_index]

            #list concatination
            result = right + left

        else:
            result = result[:len(result) -1]

        #print final result
    print("Relationship status :", result[0])



            
