import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('Unemployment_Rate_upto_11_2020.csv')

# Data Cleaning
df.columns = df.columns.str.strip()
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
df['Estimated Unemployment Rate (%)'] = pd.to_numeric(df['Estimated Unemployment Rate (%)'], errors='coerce')
df = df.dropna()

# Add Covid Period column - March 2020 lockdown
df['Covid_Period'] = df['Date'].apply(lambda x: 'After Covid' if x >= pd.Timestamp('2020-03-01') else 'Before Covid')

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# 1. COVID IMPACT BOXPLOT
plt.figure()
sns.boxplot(x='Covid_Period', y='Estimated Unemployment Rate (%)', data=df, palette=['#2E86AB', '#A23B72'])
plt.title('Impact of Covid-19 on Unemployment Rate in India', fontsize=16, fontweight='bold')
plt.xlabel('Period', fontsize=12)
plt.ylabel('Unemployment Rate (%)', fontsize=12)
plt.tight_layout()
plt.savefig('covid_impact_boxplot.png', dpi=300, bbox_inches='tight')
plt.show()

# 2. TIME SERIES TREND
monthly_avg = df.groupby('Date')['Estimated Unemployment Rate (%)'].mean().reset_index()
plt.figure()
plt.plot(monthly_avg['Date'], monthly_avg['Estimated Unemployment Rate (%)'], 
         marker='o', linewidth=2.5, markersize=6, color='#E63946')
plt.axvline(pd.Timestamp('2020-03-01'), color='black', linestyle='--', linewidth=2, label='Covid Lockdown Start')
plt.title('Monthly Average Unemployment Rate in India (2019-2020)', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Unemployment Rate (%)', fontsize=12)
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('unemployment_trend.png', dpi=300, bbox_inches='tight')
plt.show()

# 3. STATE-WISE COVID IMPACT
covid_period = df[(df['Date'] >= '2020-04-01') & (df['Date'] <= '2020-06-30')]
state_avg = covid_period.groupby('Region')['Estimated Unemployment Rate (%)'].mean().sort_values(ascending=False).head(10)
plt.figure()
sns.barplot(x=state_avg.values, y=state_avg.index, palette='Reds_r')
plt.title('Top 10 States with Highest Unemployment During Covid Peak (Apr-Jun 2020)', fontsize=14, fontweight='bold')
plt.xlabel('Average Unemployment Rate (%)', fontsize=12)
plt.ylabel('State', fontsize=12)
plt.tight_layout()
plt.savefig('state_wise_covid.png', dpi=300, bbox_inches='tight')
plt.show()

# 4. SEASONAL HEATMAP BY REGION
df['Month'] = df['Date'].dt.month
df['Month_Name'] = df['Date'].dt.strftime('%b')
heatmap_data = df.groupby(['Region', 'Month_Name'])['Estimated Unemployment Rate (%)'].mean().unstack()
month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
heatmap_data = heatmap_data.reindex(columns=[m for m in month_order if m in heatmap_data.columns])
plt.figure(figsize=(14, 8))
sns.heatmap(heatmap_data, annot=True, fmt='.1f', cmap='YlOrRd', linewidths=0.5)
plt.title('Seasonal Unemployment Trends by Region (2019-2020)', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Region', fontsize=12)
plt.tight_layout()
plt.savefig('seasonal_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()

print("Analysis Complete! 4 PNG files generated.")