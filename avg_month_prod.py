from pylab import *
from main import *

month_avg = []
months = range(1, 13)

for m in months:
	vals = [prod_tot[i] for i in range(len(prod_tot)) if months_tot[i] == m]
	month_avg.append(mean(vals))

figure()
plot(months, month_avg, marker="o", label="Production moyenne mensuelle")
xlabel("Numéro de mois")
ylabel("Production (TWh)")
title("Production électrique moyenne par mois (1995–2025)")
legend()
grid()
show()
