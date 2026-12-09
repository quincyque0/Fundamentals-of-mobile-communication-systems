import numpy as np
import matplotlib.pyplot as plt

transmitter_eirp_dbm = 65
receiver_antenna_gain_dbi = 0
receiver_noise_figure_db = 7
required_sinr_db = -2
total_link_margins_db = 12

channel_bandwidth_hz = np.linspace(5*(10**6), 100*(10**6), 100)
thermal_noise_dbm = -174 + 10 * np.log10(channel_bandwidth_hz)
receiver_sensitivity_dbm = thermal_noise_dbm + receiver_noise_figure_db + required_sinr_db
max_allowable_path_loss_db = transmitter_eirp_dbm + receiver_antenna_gain_dbi - total_link_margins_db - receiver_sensitivity_dbm

plt.plot(thermal_noise_dbm, max_allowable_path_loss_db)
plt.xlabel('Thermal Noise (dBm)')
plt.ylabel('MAPL (dB)')

plt.show()