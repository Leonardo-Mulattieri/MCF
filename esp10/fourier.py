import numpy as np
import pandas as pd
from scipy import constants, fft
import matplotlib.pyplot as plt
from scipy import optimize

file1 = pd.read_csv('https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2026/refs/heads/main/dati/trasformate_fourier/data_sample1.csv', comment = '#')
file2 = pd.read_csv('https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2026/refs/heads/main/dati/trasformate_fourier/data_sample2.csv', comment = '#')
file3 = pd.read_csv('https://raw.githubusercontent.com/s-germani/metodi-computazionali-fisica-2026/refs/heads/main/dati/trasformate_fourier/data_sample3.csv', comment = '#')

dati1 = file1[['time','meas']]
dati2 = file2[['time','meas']]
dati3 = file3[['time','meas']]

"""
fig, ax = plt.subplots(3,1,figsize = (12,6), gridspec_kw = {'height_ratios': [1, 1, 1]}, sharex=True)
fig.subplots_adjust(hspace=0.5)

ax[0].set_title('Tabella dati N.1', fontsize = 12)
ax[0].plot(dati1['time'],dati1['meas'], color ='green')
ax[0].grid('True')

ax[1].set_title('Tabella dati N.2', fontsize = 12)
ax[1].plot(dati2['time'],dati2['meas'], color = 'red')
ax[1].grid('True')

ax[2].set_title('Tabella dati N.3', fontsize = 12)
ax[2].plot(dati3['time'],dati3['meas'], color = 'blue')
ax[2].grid('True')

plt.show()
"""

#d = 1, ho controllato tutti e 3 i file per vedere i delta_t

ffts1 = fft.rfft(dati1['meas'].values)
freqs1 = fft.rfftfreq(len(ffts1), d = 1)

ffts2 = fft.rfft(dati2['meas'].values)
freqs2 = fft.rfftfreq(len(ffts2), d = 1)

ffts3 = fft.rfft(dati3['meas'].values)
freqs3 = fft.rfftfreq(len(ffts3), d = 1) 

k1= 0.5*fft.rfftfreq(ffts1.size, d = 1)
k2= 0.5*fft.rfftfreq(ffts2.size, d = 1)
k3= 0.5*fft.rfftfreq(ffts3.size, d = 1)

"""
fig, ax = plt.subplots(1,3, figsize = (6,12))

ax[0].set_title('FFT dati N.1', fontsize = 12)
ax[0].plot(k1[:int(ffts1.size/2)], np.absolute(ffts1[:ffts1.size//2])**2,'o', color ='green')
ax[0].grid('True')
ax[0].set_yscale('log')

ax[1].set_title('FFT dati N.2', fontsize = 12)
ax[1].plot(k2[:int(ffts2.size/2)], np.absolute(ffts2[:ffts2.size//2])**2,'o', color = 'red')
ax[1].grid('True')
ax[1].set_yscale('log')

ax[2].set_title('FFT dati N.3', fontsize = 12)
ax[2].plot(k3[:int(ffts3.size/2)], np.absolute(ffts3[:ffts3.size//2])**2,'o', color = 'blue')
ax[2].grid('True')
ax[2].set_yscale('log')

plt.show()
"""


def funz(logf, logA , B):
    return logA - B*logf

params, params_covariance = optimize.curve_fit(funz, np.log(k1[1:int(ffts1.size/2)+1]) , np.log(np.absolute(ffts1[1:(ffts1.size//2)+1])**2) , p0=[1,1]) 

x1 = (k1[1:int(ffts1.size/2)+1])
y1 = np.exp(funz(np.log(k1[1:int(ffts1.size/2)+1]), *params))

logA1,B1 = params

params, params_covariance = optimize.curve_fit(funz, np.log(k2[1:int(ffts2.size/2)+1]) , np.log(np.absolute(ffts2[1:(ffts2.size//2)+1])**2) , p0=[1,1]) 

x2 = (k2[1:int(ffts2.size/2)+1])
y2 = np.exp(funz(np.log(k2[1:int(ffts2.size/2)+1]), *params))

logA2,B2 = params

params, params_covariance = optimize.curve_fit(funz, np.log(k3[1:int(ffts3.size/2)+1]) , np.log(np.absolute(ffts3[1:(ffts3.size//2)+1])**2) , p0=[1,1]) 

x3 = (k3[1:int(ffts3.size/2)+1])
y3 = np.exp(funz(np.log(k3[1:int(ffts3.size/2)+1]), *params))

logA3,B3 = params

fig, ax = plt.subplots(1,3, figsize = (6,12))

ax[0].set_title('FFT+Fit dati N.1', fontsize = 12)
ax[0].plot(k1[:int(ffts1.size/2)], np.absolute(ffts1[:ffts1.size//2])**2 ,'o', color ='green')
ax[0].plot(x1,y1)
ax[0].grid('True')
ax[0].set_yscale('log')

ax[1].set_title('FFT+Fit dati N.2', fontsize = 12)
ax[1].plot(k2[:int(ffts2.size/2)], np.absolute(ffts2[:ffts2.size//2])**2 ,'o', color = 'red')
ax[1].plot(x2,y2)
ax[1].grid('True')
ax[1].set_yscale('log')

ax[2].set_title('FFT+Fit dati N.3', fontsize = 12)
ax[2].plot(k3[:int(ffts3.size/2)], np.absolute(ffts3[:ffts3.size//2])**2 ,'o', color = 'blue')
ax[2].plot(x3,y3)
ax[2].grid('True')
ax[2].set_yscale('log')

plt.show()

print(B1 , B2, B3)
#B1 è rumore bianco ; B2 è rumore rosa ; B3 è rumore marrone

plt.title('Confronto tra tutti i Fit e FFT', fontsize = 15)
plt.plot(k1[:int(ffts1.size/2)], np.absolute(ffts1[:ffts1.size//2])**2 ,'o', alpha = 0.5, color ='green', label = 'FFT N.1')
plt.plot(x1,y1, color = 'black', label = 'Fit N.1')
plt.plot(k2[:int(ffts2.size/2)], np.absolute(ffts2[:ffts2.size//2])**2 ,'o',alpha = 0.5, color = 'red', label = 'FFT N.2')
plt.plot(x2,y2, color = 'purple', label = 'Fit N.2')
plt.plot(k3[:int(ffts3.size/2)], np.absolute(ffts3[:ffts3.size//2])**2 ,'o',alpha = 0.5, color = 'blue', label = 'FFT N.3')
plt.plot(x3,y3, color= 'aqua', label = 'Fit N.3')
plt.yscale('log')
plt.legend(loc = 'best')

plt.show()
