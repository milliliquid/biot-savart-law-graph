#!/usr/bin/env python
# coding: utf-8

# In[24]:


import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as scpo

plt.rcParams['text.usetex'] = True

x = np.array([4687.985623,4564.691292,4171.356247,3547.638518,2566.923051,2167.317683,1606.252322,1220.915298,957.458147,775.1112981,646.7718683,543.2950688,441.0361596,328.7420593,250.2883678,132.1746842])
y = np.array([0.0002204,0.0002116,0.0001984,0.0001684,0.0001272,0.000101,0.0000798,0.000065,0.0000542,0.000051,0.0000346,0.0000276,0.0000374,0.000027,0.0000168,0.0000158])
x0 = np.array([4687.985623,4564.691292,4171.356247,3547.638518,2566.923051,2167.317683,1606.252322,1220.915298,957.458147,775.1112981,646.7718683,543.2950688,441.0361596,328.7420593,250.2883678,132.1746842,0])

xerror = np.array([311.3785132,298.6115411,259.2619736,201.3060706,121.9014503,93.97562764,59.5119254,39.33812756,27.3531357,19.99844787,15.32170401,11.87406799,8.771685731,5.745663228,3.894138735,1.585026621])
yerror = np.array([0.00000424971,0.00000208806,0.00000297658,0.00000357211,0.00000233238,0.00000148324,0.00000193391,0.00000164317,0.00000124097,0.00000137840,0.00000388072,0.00000215870,0.00000345832,0.00000230217,0.00000308869,0.00000182757])

plt.gca().set_xlim([0,5200])
plt.gca().set_ylim([0,0.00025])

def Line(x, gradient, intercept): 
    return gradient*x + intercept

actual_fit_parameters, covariance_matrix = scpo.curve_fit(Line,x,y)
fit_gradient = actual_fit_parameters[0] 
fit_intercept = actual_fit_parameters[1]
ybestfit = Line(x0, fit_gradient, fit_intercept)

plt.ticklabel_format(style='sci', axis='y', scilimits=(0,0))
plt.ticklabel_format(style='sci', axis='x', scilimits=(0,0))

plt.figure(1)

plt.errorbar(x, y, xerr = xerror , yerr = yerror , fmt = 'none', color = "#6D6D6D",capsize=3)
plt.plot(x0, ybestfit, color = "#8F8F8F")
plt.scatter(x,y,s=20,color = "#6D6D6D",facecolors='none')

plt.xlabel("$ 1/{( x^2 + a^2 )}^{3/2}\ \\mathrm{(m^{-3})} $",fontsize=14)
plt.ylabel("Magnetic Field ($ \mathrm{T} $)",fontsize=14)

plt.savefig('biotsavartlawgraph3.png', dpi=1200)

plt.show()

# In[ ]:




