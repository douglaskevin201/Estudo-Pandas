import pandas as pd



#creating a dataframe
df = pd.DataFrame({'Yes': [50, 21], 'No': [131, 2]})


#Assign index label to name the rows 
pd.DataFrame({'Bob': ['I liked it.', 'It was awful.'],
            'Sue': ['Pretty good.', 'Bland.']},
            index=['Product A', 'Product B'])


#Creating a Series, A series is a list
pd.Series([1, 2, 3, 4, 5])
"""So you can assign row labels to the Series the same way as before, using a -index- parameter.
    A Series does not have a column name, it only has one overall -name-"""

pd.Series([30, 35, 40], index=['2015 Sales', '2016 Sales', '2017 Sales'],
name='Product A')

"""We use the pd.read_csv() function to read the data into a DataFrame"""
wine_reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv")

#We can use the shape attibute to check how large the resulting DataFrame is
wine_reviews.shape

"""We can examine the contents of the resultant DataFrame using the head()
    command, which grabs the first five rows"""
wine_reviews.head()

#Save as csv
df.to_csv("nome_do_arquivo.csv")

#Save as csv without the index column
df.to_csv("nome_do_arquivo.csv", index=False)
