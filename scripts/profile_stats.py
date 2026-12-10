import requests
import os

USERNAME = "ruizjuand0224-dev"

# 1. Datos del usuario
user = requests.get(f"https://api.github.com/users/{USERNAME}").json()
repos = requests.get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100").json()

stars = sum(r.get("stargazers_count", 0) for r in repos if isinstance(repos, list))
followers = user.get("followers", 0)
following = user.get("following", 0)
public_repos = user.get("public_repos", 0)

# 2. Lenguajes
langs = {}
for r in repos:
    if r.get("language"):
        langs[r["language"]] = langs.get(r["language"], 0) + 1

top_langs = sorted(langs.items(), key=lambda x: x[1], reverse=True)[:5]
total = sum(langs.values()) or 1

os.makedirs("assets", exist_ok=True)

# 3. Tarjeta de Estadísticas
bars = ""
y = 90
for lang, count in top_langs:
    pct = int(count / total * 100)
    bars += f'<text x="20" y="{y}" fill="#fff" font-size="14" font-family="Arial">{lang}</text><text x="280" y="{y}" fill="#8a7cf0" font-size="14" font-family="Arial" text-anchor="end">{pct}%</text><rect x="20" y="{y+8}" width="260" height="8" rx="4" fill="#2d2d3d"/><rect x="20" y="{y+8}" width="{int(260*pct/100)}" height="8" rx="4" fill="#8a7cf0"/>'
    y += 40

svg_stats = f'''<svg width="400" height="180" xmlns="http://www.w3.org/2000/svg"><rect width="400" height="180" rx="12" fill="#0d1117"/><text x="20" y="35" fill="#8a7cf0" font-size="18" font-weight="bold" font-family="Arial">Estadísticas de GitHub</text><text x="20" y="65" fill="#fff" font-size="14" font-family="Arial">⭐ {stars} Stars  •  👥 {followers} Seguidores</text><text x="20" y="90" fill="#fff" font-size="14" font-family="Arial">📦 {public_repos} Repos  •  👤 {following} Siguiendo</text><text x="20" y="120" fill="#fff" font-size="14" font-family="Arial">🚀 {USERNAME}</text></svg>'''

svg_langs = f'''<svg width="400" height="230" xmlns="http://www.w3.org/2000/svg"><rect width="400" height="230" rx="12" fill="#0d1117"/><text x="20" y="35" fill="#8a7cf0" font-size="18" font-weight="bold" font-family="Arial">Lenguajes más utilizados</text>{bars}</svg>'''

open("assets/stats.svg", "w", encoding="utf-8").write(svg_stats)
open("assets/langs.svg", "w", encoding="utf-8").write(svg_langs)
print("Listo!")
