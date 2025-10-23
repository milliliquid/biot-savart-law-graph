#!/usr/bin/env python
# coding: utf-8

# In[24]:


import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as scpo

plt.rcParams['text.usetex'] = True

x = np.array([333.3333333,250,200,166.6666667,142.8571429,125,111.1111111,100,90.90909091,83.33333333,76.92307692,71.42857143,66.66666667,58.82352941,55.55555556])
y = np.array([0.0006482,0.0005638,0.0004676,0.0004474,0.00039,0.0003546,0.0003188,0.0002862,0.0002744,0.0002594,0.0002348,0.0002192,0.0001944,0.0001814,0.0001686])
x0 = np.array([333.3333333,250,200,166.6666667,142.8571429,125,111.1111111,100,90.90909091,83.33333333,76.92307692,71.42857143,66.66666667,58.82352941,55.55555556,0])

xerror = np.array([78.56742013,44.19417382,28.28427125,19.64185503,14.43075064,11.04854346,8.729713348,7.071067812,5.843857696,4.910463758,4.184063794,3.607687659,3.142696805,2.446736267,2.182428337])
yerror = np.array([0.00000111355,0.00000208327,0.00000092736,0.00000172047,0.00000176068,0.00000169115,0.00000177200,0.00000253772,0.00000283901,0.00000120830,0.00000208327,0.00000139284,0.00000186011,0.00000128841,0.00000136382])

plt.gca().set_xlim([0,420])
plt.gca().set_ylim([0,0.00075])

def Line(x, gradient, intercept): 
    return gradient*x + intercept

actual_fit_parameters, covariance_matrix = scpo.curve_fit(Line,x,y)
fit_gradient = actual_fit_parameters[0] 
fit_intercept = actual_fit_parameters[1]
ybestfit = Line(x0, fit_gradient, fit_intercept)

plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))

plt.figure(1)

plt.errorbar(x, y, xerr = xerror , yerr = yerror , fmt = 'none', color = "#6D6D6D",capsize=3)
plt.plot(x0, ybestfit, color = "#8F8F8F")
plt.scatter(x,y,s=20,color = "#6D6D6D",facecolors='none')

plt.xlabel("Inverse of Distance ($ \mathrm{m^{-1}} $)",fontsize=14)
plt.ylabel("Magnetic Field ($ \mathrm{T} $)",fontsize=14)

plt.savefig('biotsavartlawgraph2.png', dpi=1200)

plt.show()

# In[ ]:




