
#creating Data frame using lists
import pandas as pd
#list of strings
lst = ["geeks","for","geeks","portal","for","geeks"]
#calling the data frame constructor
df =pd.DataFrame(lst)
print (df)



#creating DataFrame from dict narray/list
#by default addresses
import pandas as pd
data = {"Name":['Tom','Nick','Krish','Jack'],
        "Age":[20,23,25,24]}
df = pd.DataFrame(data)
print(df)

#dealing with rows and columns
#column selection
import pandas as pd
#define a dictiionary containing employee data 
data = {'Name':['Jai','princi','guava','anju'],
        'Age':[23, 24, 25, 26],
        'Adress':['nakuru','nairobi','mwiki','kenol'],
        'Qualification':['Dip', 'phd', 'ba', 'ma']}
df = pd.DataFrame(data)
print(df)
print(df[['Name','Age']])

#row selection
#data.loc[]method is used to retrieve rows from pandas Data Frame
#rows can also be selected by passsing integer location to an iloc[] function
import pandas as pd
data = pd.read_csv("nba.csv", index_col="Name")
first = data.loc["Avery Bradley"]
print(first)


#indexing and selecting data 
#indexing means selecting particular rows and columns from a data frame
