#This module for generating trigonometric signals 
# 1)	sine_wave(A, f, phi, t) – Generates a sine wave with amplitude A, frequency f, phase phi, and time vector t.
# 2)	cosine_wave(A, f, phi, t) – Generates a cosine wave with similar parameters.
# 3)	exponential_signal(A, a, t) – Generates an exponential signal.

# This module generates basic signals:
# 1) Sine wave
# 2) Cosine wave
# 3) Exponential signal

import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, duration, fs=1000):
    """
    Here we Generate a sine wave signal.
    x(t) = A * sin(2*pi*f*t + phi)
    in this sine wave function it continous between -1 to 1 and 
    at t=0 it wave start from the 0.
    """
    t = np.linspace(0, duration, int(fs*duration))   # time vector
    x = A * np.sin(2 * np.pi * f * t + phi)          # sine formula
    plt.plot(t, x)
    plt.title(f"Sine Wave (A={A}, f={f}Hz)")
    plt.xlabel("Time (s)")
    plt.ylabel("x(t)")
    plt.grid(True)
    plt.show()
    return t, x

def cosine_wave(A, f, phi, duration, fs=1000):
    """
    Here we Generate a cos wave signal.
    x(t) = A * cos(2*pi*f*t + phi)
    in this sine wave function it continous between -1 to 1 and 
    at t=0 it wave start from the 0.
    """
    t = np.linspace(0, duration, int(fs*duration))
    x = A * np.cos(2 * np.pi * f * t + phi)          # cosine formula
    plt.plot(t, x)
    plt.title(f"Cosine Wave (A={A}, f={f}Hz)")
    plt.xlabel("Time (s)")
    plt.ylabel("x(t)")
    plt.grid(True)
    plt.show()
    return t, x

def exponential_signal(A, a, duration, fs=1000):
    """
    Generate an exponential signal.
    x(t) = A * exp(a * t)

    If a > 0 → exponential grows at the particular value.
    If a < 0 → exponential decays 
    """
    t = np.linspace(0, duration, int(fs*duration))
    x = A * np.exp(a * t)                            # exponential formula
    plt.plot(t, x)
    plt.title(f"Exponential Signal (A={A}, a={a})")
    plt.xlabel("Time (s)")
    plt.ylabel("x(t)")
    plt.grid(True)
    plt.show()
    return t, x

