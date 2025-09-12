import requests

def get_companies_with_name(name: str) -> list[dict]:
    try:
        url = "https://recherche-entreprises.api.gouv.fr/search"
        params = {"q": name, "per_page": 10}
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        result = data.get("results", [])

        entreprises = []
        for entreprise in result:
            info = {
                "siren": entreprise.get("siren"),
                "nom_complet": entreprise.get("nom_complet"),
                "date_creation": entreprise.get("date_creation")
            }
            entreprises.append(info)
        return entreprises

    except Exception as error:
        print("error:", error)
        return []

print(get_companies_with_name("EPITECH"))
