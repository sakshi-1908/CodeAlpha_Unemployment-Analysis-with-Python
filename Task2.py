import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv ( r'C:\Users\diwan\Desktop\task 2\Unemployment_Rate_upto_11_2020.csv')

print(data.head())
print(data.info())

print(data.isnull().sum())

data.columns = ['States','Date','Frequency','Estimated Unemployment Rate','Estimated Employed','Estimated Labour Participation Rate','Region','Longitude','Latitude']

data['Date'] = pd.to_datetime(data['Date'])

plt.figure(figsize=(14, 6))
sns.lineplot(x='Date', y='Estimated Unemployment Rate', data=data)
plt.title('Estimated Unemployment Rate Over Time')
plt.xlabel('Date')
plt.ylabel('Estimated Unemployment Rate')
plt.show()


latest_month = data['Date'].max()
latest_data = data[data['Date'] == latest_month]
plt.figure(figsize=(14,6))
sns.barplot(y='Region', x='Estimated Unemployment Rate', data=latest_data, palette='viridis')
plt.title(f'Estimated Unemployment Rate by Region in {latest_month.strftime("%B %Y")}')
plt.xlabel('Estimated Unemployment Rate')
plt.ylabel('Region')
plt.show()