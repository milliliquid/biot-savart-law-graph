#!/usr/bin/env python
# coding: utf-8

# In[24]:


import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as scpo

plt.rcParams['text.usetex'] = True

x = np.array([1.5,2.71,3.8,4.91,6.07,7.22,8.4,9.63,10.78,11.98,13.49,15.03,16.66,18.31,19.85])
y = np.array([0.0000596,0.0000696,0.0000826,0.000077,0.0000924,0.0000936,0.0000948,0.0001018,0.0001032,0.00011,0.0001166,0.0001228,0.000137,0.0001392,0.000151])

xerror = 0.01
yerror = np.array([0.000001691,0.000001122,0.000002315,0.000002933,0.000001965,0.000002676,0.000001319,0.000001772,0.000004067,0.000002387,0.000003776,0.000005093,0.000003701,0.000002973,0.000001844])

plt.gca().set_xlim([0,20])
plt.gca().set_ylim([0.00004,0.00016])

def Line(x, gradient, intercept): 
    return gradient*x + intercept

actual_fit_parameters, covariance_matrix = scpo.curve_fit(Line,x,y)
fit_gradient = actual_fit_parameters[0] 
fit_intercept = actual_fit_parameters[1]
ybestfit = Line(x, fit_gradient, fit_intercept)

plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

plt.figure(1)

plt.errorbar(x, y, xerr = xerror , yerr = yerror , fmt = 'none', color = "#6D6D6D",capsize=3)
plt.plot(x, ybestfit, color = "#8F8F8F")
plt.scatter(x,y,s=20,color = "#6D6D6D",facecolors='none')

plt.xlabel("Current ($ \mathrm{A} $)",fontsize=14)
plt.ylabel("Magnetic Field ($ \mathrm{T} $)",fontsize=14)

plt.savefig('biotsavartlawgraph1.png', dpi=1200)

plt.show()

# In[ ]:




