import pandas as pd
import matplotlib.pyplot as plt

xAxis =
yAxis =

df = pd.read_csv('data.csv')

df.plot(kind = 'scatter', x = 'xAxis', y = 'yAxis')

plt.show()
# basic version, needs the database with data to expand on fully