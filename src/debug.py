# Temporary Testing Simulation 2

import numpy as np
from model import M, M_inv, C, K, A, B
import math
from scipy.integrate import solve_ivp
import scipy.linalg
import matplotlib.pyplot as plt

# print(np.linalg.eigvals(C))
# print(np.linalg.eigvals(K))

# print(np.max(np.abs(C - C.T)))
# print(C)
# print(np.diag(C))

# print(M)

# print("K min eig:", np.min(np.linalg.eigvalsh((K+K.T)/2)))
# print(B)

def truncate(number, decimals):
    """Truncates a number to a specified number of decimal places."""
    if decimals < 0:
        raise ValueError("Decimals must be a non-negative integer")
    factor = 10.0**decimals
    return math.trunc(number * factor) / factor

eigvals, eigvecs = scipy.linalg.eig(K, M)
omega_n = np.sqrt(np.real(eigvals))
freq_hz = omega_n / (2*np.pi)

print(freq_hz)
print('\n')
print(eigvecs)

# for i in range(len(eigvals)):
#     print(truncate(freq_hz[i], 3), eigvecs[i])
#     print('\n')

# # Alternative Plotting
# fig, ax1 = plt.subplots(figsize=(12, 9))

# ax1.plot(t, x[:, 0], color='blue', linewidth=3, label='Carbody Bounce')

# ax2 = ax1.twinx()
# ax2.plot(t, x[:, 1], color='green', linewidth=3, label='Carbody Roll')
# ax2.plot(t, x[:, 2], color='orange', linewidth=3, label='Carbody Pitch')

# # plt.plot(t,((x[:, 0] + b_1 * x[:, 2]) - x[:, 3]), color='red', linewidth = 3, label = 'Front Suspension Travel')
# # plt.plot(t,q_ddot[:, 0], color='blue',linewidth = 3, label='Carbody Bounce Acceleration')
# # plt.plot(time,x[:,0], color='purple', linewidth = 3, label = 'Carbody Bounce Acceleration - Skyhook')

# plt.title('Railcar Response')
# ax1.set_xlabel('Time [s]')
# ax1.set_ylabel('Displacement [m]')
# ax2.set_ylabel('Rotation [rad]')

# # Combine legends from both axes
# h1, l1 = ax1.get_legend_handles_labels()
# h2, l2 = ax2.get_legend_handles_labels()
# ax1.legend(h1 + h2, l1 + l2, loc='upper right')

# plt.grid()
# plt.savefig('figures/all3_labeled.png')
# plt.show()