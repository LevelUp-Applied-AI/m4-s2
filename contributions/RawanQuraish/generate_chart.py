import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv('C:/Users/User/aispire/m4-s2/data/student_data.csv')


plt.figure(figsize=(10, 6))
sns.set_style("whitegrid")      
sns.set_context("talk")        

sns.scatterplot(
    data=df,
    x='study_hours_weekly',
    y='gpa',
    hue='department',
    size='gpa',
    sizes=(50, 200),
    palette='Set2',
    alpha=0.8
)


sns.regplot(
    data=df,
    x='study_hours_weekly',
    y='gpa',
    scatter=False,
    color='gray',
    line_kws={'linestyle':'--'}
)


plt.title('Impact of Study Hours on Student GPA by Department')
plt.xlabel('Weekly Study Hours')
plt.ylabel('GPA')
plt.legend(title='Department')
plt.grid(False)


plt.savefig('contributions/RawanQuraish/chart.png', dpi=200, bbox_inches='tight')

plt.show()