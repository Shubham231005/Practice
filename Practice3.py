#standard Deviation
#ek standard deviation kisi bhi dataset ya array ka kya batata hai ,
#standard deviation agr low hoga toh matlab saare points average ya mean se nazdeek hai
#standard deviation jyadda hona  matlab values mein boht high difference hai
import numpy as np
# yaha humne ek car ke speed ka array dikhaya hai
speed = [ 90,100,120,40,50,80,90,85,87,97,89]
y =['car1','car2','car3','car4','car5','car6','car7','car8','car9','car10','car11']
mean = np.mean(speed)
standard_deviation = np.std(speed)
print(standard_deviation)
print(mean)
import matplotlib.pyplot as plt
plt.scatter(speed,y)
plt.show()

