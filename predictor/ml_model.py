import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = pd.read_csv("dataset/house_price_dataset.csv")

X = data[['Area_sqft','Bedrooms','Bathrooms','Floors','Age_of_House','Location_Score','Garage_Spaces']]
y = data['Price']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = LinearRegression()
model.fit(X_train,y_train)

accuracy = model.score(X_test,y_test)

def predict_house(area, bedrooms, bathrooms, floors, age, location, garage):

    prediction = model.predict([[area, bedrooms, bathrooms, floors, age, location, garage]])

    return prediction[0], accuracy