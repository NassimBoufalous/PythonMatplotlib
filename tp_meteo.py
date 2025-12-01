import csv
import os
import matplotlib.pyplot as matplop


def creer_csv_si_absent(nom_fichier):
    if not os.path.exists(nom_fichier):
        donnees_exemple = [
            ["date", "temperature", "humidite", "pluie"],
            ["2025-01-01", "12", "80", "0"],
            ["2025-01-02", "14", "75", "1"],
            ["2025-01-03", "11", "85", "0"],
            ["2025-01-04", "10", "90", "1"],
            ["2025-01-05", "13", "78", "1"]
        ]
        with open(nom_fichier, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerows(donnees_exemple)
        print(f"Fichier {nom_fichier} créé automatiquement.\n")


def charger_donnees(nom_fichier):
    donnees = []
    with open(nom_fichier, newline="", encoding="utf-8") as f:
        lecteur = csv.DictReader(f)
        for ligne in lecteur:
            donnees.append({
                "date": ligne["date"],
                "temperature": float(ligne["temperature"]),
                "humidite": float(ligne["humidite"]),
                "pluie": int(ligne["pluie"])
            })
    return donnees


def calculer_stats(donnees):
    temperatures = []
    humidites = []
    jours_pluie = 0

    for ligne in donnees:
        temperatures.append(ligne["temperature"])
        humidites.append(ligne["humidite"])
        if ligne["pluie"] == 1:
         jours_pluie += 1

    stats = {
        "temperature_moyenne": sum(temperatures) / len(temperatures),
        "temperature_min": min(temperatures),
        "temperature_max": max(temperatures),
        "humidite_moyenne": sum(humidites) / len(humidites),
        "jours_pluie": jours_pluie
    }
    return stats


def afficher_rapport(stats):
    print("----- RAPPORT MÉTÉO -----")
    print(f"Température moyenne : {stats['temperature_moyenne']:.2f} °C")
    print(f"Température minimale : {stats['temperature_min']:.2f} °C")
    print(f"Température maximale : {stats['temperature_max']:.2f} °C")
    print(f"Humidité moyenne     : {stats['humidite_moyenne']:.2f} %")
    print(f"Jours de pluie       : {stats['jours_pluie']} jours")
    print("-------------------------\n")


def tracer_temperature(donnees):
    dates = []
    temperatures = []

    for ligne in donnees:
        dates.append(ligne["date"])
        temperatures.append(ligne["temperature"])

    matplop.plot(dates, temperatures, marker="o")
    matplop.title("Évolution des températures")
    matplop.xlabel("Date")
    matplop.ylabel("Température (°C)")
    matplop.grid(True)
    matplop.show()


def main():
    nom_fichier = "meteo.csv"

    creer_csv_si_absent(nom_fichier)
    donnees = charger_donnees(nom_fichier)
    stats = calculer_stats(donnees)
    afficher_rapport(stats)
    tracer_temperature(donnees)


if __name__ == "__main__":
    main()
