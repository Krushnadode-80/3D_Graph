import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Salary":[12000,30000,50000,98000,57000,35000,20000,65000,34000,98000]
}

df =pd.DataFrame(data)
df["Age"] =[23, 25, 28, 32, 35, 40, 44, 48, 52, 58]
df["Experience"] =[1, 2, 2.4, 3, 4.5, 6, 7, 8, 9, 5]



ax =plt.axes(projection ="3d")

ax.scatter(df["Age"],df["Salary"],df["Experience"])
ax.set_title("Show in 3D")
ax.set_xlabel("Age")
ax.set_ylabel("Salary")
plt.show()