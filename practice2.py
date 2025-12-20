#Learning 1 Machine Learning models
# mean = sumofallvalues/totalnoofvalues
# eg : mean = (2+3+4)/3
# mode =  The most common value is mode
# eg : arr = [2,3,4,1,2,4,2,5,2,6,7,9,10], here the most common value is 2.
#median = middle value of array  if even array then we need to find mean of medians , and if odd then single middle value.
import numpy as np
arr = [20,30,40,50,40,60,70,80,90,100]
#mean
mean = np.mean(arr)
#median
median = np.median(arr)
#mode
#need to import stats from scipy
from scipy import stats
mode = stats.mode(arr)
#printing the Values
print(mean)
print(median)
print(mode)