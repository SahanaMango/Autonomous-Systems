#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Linear Least Squares

@author: nathanosikowicz
"""
# import python libraries for math/plotting
import numpy as np
import matplotlib.pyplot as plt

# define parameters
x = np.array([[1],[2],[3],[4]]) # input data
y = np.array([[6],[5],[7],[10]]) # output data
X = x**2 # design matrix

### Least Squares Solution
beta = np.dot(np.dot(np.linalg.inv((np.dot(X.T,X))),X.T),y)

### Plotting Vector
x_plot = np.linspace(0,10,100)
# lest test the beta value
y_plot = beta[0]*(x_plot**2)

### Plotting
plt.scatter(x,y,color='r') # plot data
plt.plot(x_plot,y_plot,color='b') # plot estimate

plt.title("Linear Least Squares")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend(['data','estimate'])
plt.minorticks_on()
plt.grid(which='minor', color='#DDDDDD', linestyle=':', linewidth=0.5)