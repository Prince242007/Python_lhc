# This module for generating unitary signals
# 1)	unit_step(n) – Generates a unit step signal.
# 2)    unit_impulse(n) – Generates a unit impulse signal.
# 3)	ramp_signal(n) – Generates a ramp signal.


import numpy as np
import matplotlib.pyplot as plt


def unit_step(n):

    ''' Here we Making unit step function , in this function
        u[n]=1 if time >=0 otherwise  u[n]=0
        here time range is -n to n+1 
    '''
    t = np.arange(-n, n+1)   
    x = (t >= 0).astype(int) 
    plt.stem(t, x)
    plt.title("Unit Step u[n]")
    plt.xlabel("n")
    plt.ylabel("u[n]")
    plt.grid(True)
    plt.show()
    return t, x

def unit_impulse(n):
    ''' Here we Making unit step function , in this function
        u[n]=1 if time =0 otherwise  u[n]=0
        here time range is -n to n+1 
    '''
    t = np.arange(-n, n+1)
    x = (t == 0).astype(int) 
    plt.stem(t, x)
    plt.title("Unit Impulse δ[n]")
    plt.xlabel("n")
    plt.ylabel("δ[n]")
    plt.grid(True)
    plt.show()
    return t, x

def ramp_signal(n):
    ''' Here we Making unit step function , in this function
        u[n]=n iftime >=0  because here ramp start from the zero
        here time range is 0  to n+1 
    '''
    t = np.arange(0, n+1) 
    x = t                 
    plt.stem(t, x)
    plt.title("Ramp Signal r[n]")
    plt.xlabel("n")
    plt.ylabel("r[n]")
    plt.grid(True)
    plt.show()
    return t, x