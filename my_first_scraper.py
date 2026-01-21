import requests
from bs4 import BeautifulSoup
import re


def request_github_trending(url):
    """
    Envoie une requête GET à l'URL et retourne l'objet Response
    """
    return requests.get(url)


def extract(page):
    """
    Parse le HTML et retourne tous les éléments correspondant aux lignes de dépôts
    """
    parsed = BeautifulSoup(page.text, "html.parser")
    
    # Cherche d'abord avec article
    repo_elements = parsed.select("article.Box-row")
    
    # Si vide, cherche avec div
    if len(repo_elements) == 0:
        repo_elements = parsed.select("div.Box-row")
    
    return repo_elements


def transform(html_repos):
    """
    Convertit les éléments HTML en liste de dictionnaires
    Format: [{'developer': NAME, 'repository_name': REPOS_NAME, 'nbr_stars': NBR_STARS}, ...]
    """
    result_list = []
    
    for element in html_repos:
        # Initialiser les valeurs
        dev_name = ""
        repo_title = ""
        star_count = 0
        
        # Trouver le h1 contenant le lien
        header = element.select_one("h1")
        if header:
            link = header.select_one("a[href]")
            if link:
                # Extraire le chemin (ex: "/facebook/react")
                route = link.get("href", "").strip("/")
                parts = route.split("/")
                
                if len(parts) >= 2:
                    dev_name = parts[0]
                    repo_title = parts[1]
        
        # Trouver le lien vers les stargazers
        star_link = element.select_one("a[href$='/stargazers']")
        if star_link:
            # Extraire le texte et nettoyer
            text_content = star_link.get_text(strip=True)
            # Garder seulement chiffres et virgules
            digit_string = re.sub(r"[^\d,]", "", text_content)
            if digit_string:
                star_count = int(digit_string.replace(",", ""))
        
        # Ajouter à la liste seulement si on a trouvé un dev name
        if dev_name:
            result_list.append({
                "developer": dev_name,
                "repository_name": repo_title,
                "nbr_stars": star_count
            })
    
    return result_list


def format(repositories_data):
    """
    Convertit la liste de dictionnaires en chaîne CSV
    Colonnes: Developer,Repository Name,Number of Stars
    Séparateurs: ',' pour colonnes, '\n' pour lignes
    """
    # En-tête
    csv_lines = ["Developer,Repository Name,Number of Stars"]
    
    # Parcourir les données
    for entry in repositories_data:
        dev = str(entry.get("developer", "")).replace(",", " ")
        name = str(entry.get("repository_name", "")).replace(",", " ")
        stars = str(entry.get("nbr_stars", ""))
        
        csv_lines.append(f"{dev},{name},{stars}")
    
    return "\n".join(csv_lines)


# Test du code
if __name__ == "__main__":
    URL = "https://storage.googleapis.com/qwasar-public/track-ds/trending_14_06_2022"
    
    # Étape 0: Request
    page = request_github_trending(URL)
    
    # Étape 1: Extract
    html_repos = extract(page)
    
    # Étape 2: Transform
    repos_data = transform(html_repos)
    
    # Étape 3: Format
    csv_result = format(repos_data)
    
    print(csv_result)