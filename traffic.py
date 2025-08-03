import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\PALASH\Downloads\US_Accidents_March23.csv\US_Accidents_March23.csv")

# Convert start time to datetime
df['Start_Time'] = pd.to_datetime(df['Start_Time'])

# Extract hour
df['Hour'] = df['Start_Time'].dt.hour

# Plot accident frequency by hour
plt.figure(figsize=(10, 5))
sns.countplot(x='Hour', data=df, palette='pastel')
plt.title("Accidents by Hour of Day")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.grid(True)
plt.show()

# Top 10 weather conditions causing accidents
top_weather = df['Weather_Condition'].value_counts().nlargest(10)
top_weather.plot(kind='bar', color='skyblue', title="Top 10 Weather Conditions in Accidents")
plt.ylabel("Number of Accidents")
plt.show()

# Top 10 states with most accidents
df['State'].value_counts().head(10).plot(kind='bar', color='salmon', title="Accidents by State")
plt.ylabel("Accidents")
plt.show()
