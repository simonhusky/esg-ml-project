python
import seaborn as sns
import pandas as pd

df = sns.load_dataset('iris')
df.to_csv('iris.csv', index=False)
print("CSV 文件已保存")