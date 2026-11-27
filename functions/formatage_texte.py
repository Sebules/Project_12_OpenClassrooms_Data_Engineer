
def formater_donnees(data: dict) -> dict:
    km = data["distance"] / 1000
    minutes_totales = round(data["elapsed_time"] / 60)
    h, m = divmod(minutes_totales, 60)
    return {
        "sport": data["sport_declare"],
        "distance": f"{km:.1f}".replace(".", ",") + " km" if km > 0 else "ne pas mentionner de distance pour ce sport",
        "duree": f"{h} h {m:02d} min" if h else f"{m} min",
    }