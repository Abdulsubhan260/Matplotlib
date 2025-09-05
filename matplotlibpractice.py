import numpy as np
import matplotlib.pyplot as plt
#  FOR SCATTER PLOT
x=np.random.random(50)*100
y=np.random.random(50)*100
x=np.random.random(1000)*100
y=np.random.random(1000)*100

plt.scatter(x,y,s=150,c='r',marker="*",alpha=0.3)
plt.grid()
plt.show()
#  (all notes are on notepad)


# FOR LINE CHART
year=[2006+ x for x in range(16)]
weight=[54,45,67,89,45,27,89,67,34,45,54,65,23,123,76,23]

plt.plot(year,weight,c='r',lw=3,linestyle='--')
plt.show()


# FOR BARGRAPH

x=["c++","python","c#","c","java","Go",'html']
y=[23,120,56,78,43,23,12]

plt.bar(x,y,color='red',align="edge",width=0.5,edgecolor="green",lw=3)
plt.show()


# FOR PIECHART

lang=["python","c++","c#","Go","java"]
vote=[50,34,32,23,4]
explodes=[0.1,0,0,0,0]
plt.pie(vote,labels=lang,explode=explodes,autopct="%.2f%%")
plt.show()

 
#  PLOT COSTOMIZATION

stock1=[23,34,45,67,87]
stock2=[23,34,56,78,54]
stock3=[23,45,76,89,12]
plt.plot(stock1,label="Apple")
plt.plot(stock2,label="Microsoft")
plt.plot(stock3,label="Tesla")
# plt.legend()
# plt.legend(loc='lower center')
plt.show()

x=["python","c++","c#"]
y=[12,11,10]
plt.pie(y,labels=None)
plt.legend(labels=x)
plt.show()



# CONCEPT OF SUBPLOT
x1,y1=np.random.random(100),np.random.random(100)
x2,y2=np.arange(100),np.random.random(100)

plt.figure(1)
plt.scatter(x1,y1)

plt.figure(2)
plt.plot(x2,y2)

plt.show()
# in this way we can have two graphs with the help of same code 1st one is scatter and other is line but real concept of subploting is starting down.



x=np.arange(100)
fig,axs=plt.subplots(2,2) # means now we have one window with four portions.[(o,o),(0,1),(1,0),(1,1)]

axs[0,0].plot(x,np.sin(x))
axs[0,0].set_title("sinewave")

axs[0,1].plot(x,np.cos(x))
axs[0,1].set_title("cosinewave")

axs[1,0].plot(x,np.random.random(len(x)))
axs[1,0].set_title("random function")

axs[1,1].plot(x,np.log(x))
axs[1,1].set_title('log function')

plt.show()

# 3D PLOTING
ax=plt.axes(projection="3d")
x=np.random.random(100)
y=np.random.random(100)
z=np.random.random(100)
ax.scatter(x,y,z)
ax.set_title("3D plot")
plt.show()
# for line graph

ax=plt.axes(projection="3d")
x=np.arange(0,50,0.1)
y=np.arange(0,50,0.1)
z=np.cos(x+y)
ax.plot(x,y,z)
ax.set_title("3D plot")
plt.show()


# SURFACE PLOT
ax=plt.axes(projection="3d")
x=np.arange(-5,5,0.1)
y=np.arange(-5,5,0.1)
x,y=np.meshgrid(x,y)
z=np.sin(x)*np.cos(y)
ax.plot_surface(x,y,z,cmap="Spectral")
ax.set_title("3D plot")
plt.show()

