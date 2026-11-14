
def formater_donnees(data: dict) -> dict:
    km = data["Distance"] / 1000
    minutes_totales = round(data["Temps écoulé"] / 60)
    h, m = divmod(minutes_totales, 60)
    return {
        "sport": data["Type de sport"],
        "distance": f"{km:.1f}".replace(".", ",") + " km" if km > 0 else "ne pas mentionner de distance pour ce sport",
        "duree": f"{h} h {m:02d} min" if h else f"{m} min",
    }