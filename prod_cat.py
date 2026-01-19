from pylab import *
from main import *

years = sorted(list(set(years_tot)))

def annual_sum(years_ref, values_ref):
    return [sum(values_ref[i] for i in range(len(values_ref)) if years_ref[i] == y) for y in years]

figure()
plot(years, annual_sum(years_tot, prod_tot), label="Total", linewidth=2)

plot(years, annual_sum(years_nuc, prod_nuc), label="Nucléaire")
plot(years, annual_sum(years_hyd, prod_hyd), label="Hydraulique")
plot(years, annual_sum(years_eol, prod_eol), label="Éolien")
plot(years, annual_sum(years_sol, prod_sol), label="Solaire")
plot(years, annual_sum(years_thf, prod_thf), label="Thermique fossile")
plot(years, annual_sum(years_thr, prod_thr), label="Thermique renouvelable")

xlabel("Année")
ylabel("Production annuelle (TWh)")
title("Évolution annuelle de la production par énergie")
legend()
grid()

figure()
months = range(1, 13)

def monthly_avg(years_ref, months_ref, values_ref):
    res = []
    for m in months:
        vals = [values_ref[i] for i in range(len(values_ref))
                if months_ref[i] == m and years_ref[i] >= 2014]
        res.append(mean(vals))
    return res

avg_nuc = monthly_avg(years_nuc, months_nuc, prod_nuc)
avg_hyd = monthly_avg(years_hyd, months_hyd, prod_hyd)
avg_eol = monthly_avg(years_eol, months_eol, prod_eol)
avg_sol = monthly_avg(years_sol, months_sol, prod_sol)
avg_thf = monthly_avg(years_thf, months_thf, prod_thf)
avg_thr = monthly_avg(years_thr, months_thr, prod_thr)

avg_total = [
    avg_nuc[i] + avg_hyd[i] + avg_eol[i] +
    avg_sol[i] + avg_thf[i] + avg_thr[i]
    for i in range(12)
]

plot(months, avg_nuc, label="Nucléaire")
plot(months, avg_hyd, label="Hydraulique")
plot(months, avg_eol, label="Éolien")
plot(months, avg_sol, label="Solaire")
plot(months, avg_thf, label="Thermique fossile")
plot(months, avg_thr, label="Thermique renouvelable")
plot(months, avg_total, label="Total", linewidth=2)

xlabel("Mois")
ylabel("Production moyenne (TWh)")
title("Production moyenne mensuelle par filière (2014–2025)")
legend()
grid()
show()