#Variance
#standard Deviation and Variance almost same hi batatate hai that how far the points are in disparsion. like in average points se kitna close hai saare points
#variance theoritically most preferred hota hai , whereas standard deviation practically jyaada consider kiya jaata hai
#when we Sqrt the variance = standard deviation
#when we standard devation * standard devation = variance
import numpy as np
speed = [90,91,93,98,96.5,99,95,94,92]
var = np.var(speed)
print(var)
std = np.std(speed)
print(std)