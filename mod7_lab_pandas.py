import pandas as pd


#1 Create
#1.1 Create from a CSV
df = pd.read_csv('./telco_churn.csv')

#1.2 Create from a Dictionary
tempdict = {'col1':[1,2,3], 'col2':[4,5,6], 'col3':[7,8,9]}
dictdf = pd.DataFrame.from_dict(tempdict)

#2 Read
#2.1 Show Top 5 and Bottom 5 Rows
df.head()
dictdf.head()
df.tail()

#2.2 Show Columns and Data Type
df.columns
df.dtypes

#2.3 Summary Statistics
df.describe() #Only does integer and floats
df.describe(include='object') #Includes objects along with int and floats

#2.4 Filtering Columns
df.State #Pulls just state column
df['International plan'] #for names with space
df[['State', 'International plan']] #array grabs multiple columns
df.State.unique() #gets unique values

#2.5 Filtering on Rows
df[df['International plan']=='No'] #filters for this column condition showing only those rows
df[(df['International plan']=='No') & (df['Churn']==False)] #filters for multiple column conditions

#2.6 Indexing with iloc
df.iloc[14] #grabs 15th row, zero index is first row
df.iloc[14,0] #grabs just first column of 15th row
df.iloc[14,-1] #grabs just last column of 15th row
df.iloc[22:33] #grab slice from data

#2.7 Indexing with loc
state = df.copy()
state.set_index('State', inplace=True) #designate index
state.head()
state.loc['OH']

#3 Update
#3.1 Dropping Rows
df.isnull().sum() #Shows number of rows with missing values
df.dropna(inplace=True) #drops rows with missing values

#3.2 Dropping Columns
df.drop('Area code', axis=1) #drops area code column


#3.3 Creating Calculated Columns
df['New Column'] = df['Total night minutes'] + df['Total intl minutes'] #adds new column to end of data

#3.4 Updating an Entire Column
df['New Column'] = 100 #changes all values in column to 100

#3.5 Updating a Single Value
df.iloc[0,-1] = 10 # changes just the value of first row, last column to 10

#3.6 Condition Based Updating using Apply
df['Churn Binary'] = df['Churn'].apply(lambda x: 1 if x==True else 0) #creates new column that uses apply to run lambda function on other row

#4 Delete/Output
#4.1 Output to CSV
df.to_csv('output.csv')

#4.2 Output to JSON
df.to_json()

#4.3 Output to HTML
df.to_html()

#Delete a DataFrame
del df 
