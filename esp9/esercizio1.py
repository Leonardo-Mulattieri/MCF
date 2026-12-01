import numpy as np
import matplotlib.pyplot as plt
from scipy import integrate

#parametri e condizioni iniziali 
m = 0.5 #kg
k = 3 #N/m
C = 0.5 #Ns/m

x0 = 0 #m
v0 = 0 #m/s



def f(t, wf):
    return (2*np.sin(wf*t))

gamma = C / (2*m)
w0 = np.sqrt(k/m)

#P = J
def drdt(r , t, g , o , m , k ,  f):
    dxdt = r[1]
    dydt = -2 * g * r[1] - o**2 *r[0] + f(t, k)/m
    return (dxdt , dydt)

time = np.linspace(0 , 100, 1000)
init = (x0 ,v0)

wt = np.linspace(1, 10 , 10)

for i in range(len(wt)):


    # arr = integrate.odeint( funzione , parametro 1 , parametro 2, args = (tutti gli altri parametri)
    #arr è un arr bidimensionale per definizione
    
    arr = integrate.odeint(drdt , init, time, args = (gamma , w0, m , wt[i] , f))

    """
    for i in range(len(arr)):
    print(f(time[i]))
    print(arr[i])
    """
    
        
    fig, ax = plt.subplots( 3, 1 , figsize = (9 , 6), gridspec_kw={'height_ratios': [1, 1, 1]}, sharex=True)
    fig.subplots_adjust(hspace=0.25)
        
    ax[0].set_title('F(t)', fontsize=16, color='darkred')
    ax[0].plot( time, f(time , wt[i]) ,color='darkorange') 
    ax[0].grid(True)
      
    ax[1].set_title('x(t)', fontsize=16, color='blue')
    ax[1].plot( time , arr[:, 0], color = 'blue' )
    ax[1].grid(True)

    ax[2].set_title(' v(t)', fontsize=16, color='green')
    ax[2].plot( time , arr[:, 1], color = 'green' )
    ax[2].grid(True)

plt.show()
        
        
