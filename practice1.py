import matplotlib.pyplot as plt
from scipy import stats
x = [2,3,4,5,6,78,9,100]
y = [40,50,80,100,120,230,110,120]
slope , intercept, r, p, std_err = stats.linregress(x,y)
def shubham(x):
    return slope*x + intercept
model = list(map(shubham,x))
plt.scatter(x,y)
plt.plot(model,x)
plt.show()

