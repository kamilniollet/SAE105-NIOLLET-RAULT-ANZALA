from pylab import *
from main import *

years = sorted(list(set(years_tot)))

def annual_sum(years_ref, values_ref, y):
    return sum(values_ref[i] for i in range(len(values_ref)) if years_ref[i] == y)

sources = [("Nucléaire", years_nuc, prod_nuc), ("Hydraulique", years_hyd, prod_hyd), ("Éolien", years_eol, prod_eol), ("Solaire", years_sol, prod_sol), ("Thermique fossile", years_thf, prod_thf), ("Thermique renouvelable", years_thr, prod_thr)]

figure()
bottom = zeros(len(years))

total_year = [annual_sum(years_tot, prod_tot, y) for y in years]

for name, y_ref, prod in sources:
    vals = [annual_sum(y_ref, prod, y) for y in years]
    percent = [100 * vals[i] / total_year[i] if total_year[i] != 0 else 0 for i in range(len(vals))]
    bar(years, percent, bottom=bottom, label=name)
    bottom += percent

xlabel("Année")
ylabel("Part (%)")
title("part annuelle de la production par énergie (1995–2025)")
legend()
grid()
show()
