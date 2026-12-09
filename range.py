import numpy as np
import matplotlib.pyplot as plt

P_bs = 46
L_feeder = 2.9
G_bs = 21
G_mimo = 3
IM = 1
PenM = 15
shu_ue= 6
sinr_dl = 2

hbs = 30
hms = 1.5
s = 44.9 - 6.55 * np.log10(hbs)

f = np.linspace(400, 4000, 200)
bw = 20 * (10**6)
noise1 = -174 + 10 * np.log10(bw)
rxsens1 = shu_ue+ noise1 + sinr_dl
mapl1 = P_bs - L_feeder + G_bs + G_mimo - IM - PenM - rxsens1

a1 = 3.2 * (np.log10(11.75 * hms)) ** 2 - 4.97
A = np.where(f <= 1500, 69.55, 46.3)
B = np.where(f <= 1500, 26.16, 33.9)
L_clutter = np.where(f <= 1500, 0, 3)

poter1 = A + B * np.log10(f) - 13.82 * np.log10(hbs) - a1 + L_clutter
d1 = 10 ** ((mapl1 - poter1) / s)

bw = np.linspace(1.4, 100, 200)
f2 = 1800
noise2 = -174 + 10 * np.log10(bw * (10**6))
rxsens2 = shu_ue+ noise2 + sinr_dl
mapl2 = P_bs - L_feeder + G_bs + G_mimo - IM - PenM - rxsens2

a2 = 3.2 * (np.log10(11.75 * hms)) ** 2 - 4.97
poter2 = 46.3 + 33.9 * np.log10(f2) - 13.82 * np.log10(hbs) - a2 + 3
d2 = 10 ** ((mapl2 - poter2) / s)

plt.figure(figsize=(8, 7))

plt.subplot(2, 1, 1)
plt.plot(f, d1)
plt.xlim(400, 4000)
plt.xlabel('f, МГц')
plt.ylabel('Cell Range DL, км')
plt.grid()

plt.subplot(2, 1, 2)
plt.plot(bw, d2)
plt.xlim(0, 100)
plt.xlabel('BW, МГц')
plt.ylabel('Cell Range DL, км')
plt.grid()

plt.tight_layout()
plt.show()