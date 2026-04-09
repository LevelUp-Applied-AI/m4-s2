# generate_chart.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('C:/Users/User/aispire/m4-s2/data/student_data.csv')
  

plt.figure(figsize=(10, 6))
sns.scatterplot(
    data=df,
    x='study_hours_weekly',  
    y='gpa',                  
    hue='department',          
    palette='colorblind'       
)


plt.title('Students Who Study More Hours Have Higher GPA')  
plt.xlabel('Study Hours per Week')                       
plt.ylabel('GPA')                                           
plt.legend(title='Department')                              
plt.grid(False)                                             


plt.savefig('contributions/RawanQuraish/chart.png', dpi=150, bbox_inches='tight')

plt.show()