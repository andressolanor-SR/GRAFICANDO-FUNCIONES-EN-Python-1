import numpy as np
import numpy as np
import matplotlib.pyplot as plt

# Parámetros
A = 1

# Vector de tiempo
t = np.linspace(0, 6, 1000)

# Función x(t)
x = A * np.exp(-t/3) * np.cos(2*np.pi*t + np.pi/4)

# Primera derivada
dx = A * np.exp(-t/3) * (
    -(1/3)*np.cos(2*np.pi*t + np.pi/4)
    - 2*np.pi*np.sin(2*np.pi*t + np.pi/4)
)

# Segunda derivada
d2x = A * np.exp(-t/3) * (
    (1/9 - 4*np.pi**2)*np.cos(2*np.pi*t + np.pi/4)
    + (4*np.pi/3)*np.sin(2*np.pi*t + np.pi/4)
)

# Subplots (similar a MATLAB)
plt.figure(figsize=(8, 8))

plt.subplot(3, 1, 1)
plt.plot(t, x)
plt.title('x(t)')
plt.ylabel('Posición (m)')
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, dx)
plt.title("x'(t)")
plt.ylabel('Velocidad (m/s)')
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(t, d2x)
plt.title("x''(t)")
plt.ylabel('Aceleración (m/s²)')
plt.xlabel('Tiempo (s)')
plt.grid()

plt.tight_layout()
plt.show()