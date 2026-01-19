from pylab import *
import csv

def csv_démystification(file):
    years = []
    months = []
    prod = []

    with open(file) as fic:
        reader = csv.reader(fic, delimiter=";")
        next(reader)

        for row in reader:
            if row[2] != "":
                date = row[0]
                val = float(row[2].replace(",", "."))

                years.append(int(date.split("-")[0]))
                months.append(int(date.split("-")[1]))
                prod.append(val)

    return years, months, prod

years_tot, months_tot, prod_tot = csv_démystification("evo_prod.csv")

years_nuc, months_nuc, prod_nuc = csv_démystification("evo_prod_nucleaire.csv")
years_hyd, months_hyd, prod_hyd = csv_démystification("evo_prod_hydraulique.csv")
years_eol, months_eol, prod_eol = csv_démystification("evo_prod_eolien.csv")
years_sol, months_sol, prod_sol = csv_démystification("evo_prod_solaire.csv")
years_thf, months_thf, prod_thf = csv_démystification("evo_prod_thermique_fossile.csv")
years_thr, months_thr, prod_thr = csv_démystification("evo_prod_thermique_renouv.csv")

if __name__ == "__main__":
    import avg_month_prod
    import prod_cat
    import prod_cat_evo