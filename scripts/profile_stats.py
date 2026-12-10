import requests
import os

USERNAME = "ruizjuand0224-dev"

user = requests.get(f"https://api.github.com/users/{USERNAME}").json()
repos = requests.get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100").json()

stars = sum(r.get("stargazers_count", 0) for r in repos if isinstance(repos, list))
followers = user.get("followers", 0)
following = user.get("following", 0)
public_repos = user.get("public_repos", 0)

# Colores por lenguaje
COLORS = {
    "JavaScript": "#f1e05a",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
    "Python": "#3572A5",
    "Java": "#b07219",
    "TypeScript": "#2b7489",
}

langs = {}
for r in repos:
    if r.get("language"):
        langs[r["language"]] = langs.get(r["language"], 0) + 1

top_langs = sorted(langs.items(), key=lambda x: x[1], reverse=True)[:5]
total = sum(langs.values()) or 1

os.makedirs("assets", exist_ok=True)

# TARJETA 1 - ESTADISTICAS BONITA
svg_stats = f'''<svg width="400" height="190" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1a0b2e"/>
      <stop offset="100%" stop-color="#0d1117"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#8a7cf0"/>
      <stop offset="100%" stop-color="#ff6b9d"/>
    </linearGradient>
  </defs>
  <rect width="400" height="190" rx="16" fill="url(#bg)" stroke="#8a7cf0" stroke-opacity="0.4" stroke-width="1.5"/>
  <text x="24" y="38" fill="#fff" font-size="19" font-weight="bold" font-family="Segoe UI, Arial">Estadísticas de GitHub</text>
  <text x="24" y="58" fill="#8a7cf0" font-size="12" font-family="Arial">@{USERNAME}</text>
  
  <rect x="24" y="75" width="165" height="48" rx="10" fill="#ffffff" fill-opacity="0.08"/>
  <text x="38" y="95" font-size="20">⭐</text>
  <text x="68" y="94" fill="#fff" font-size="20" font-weight="bold" font-family="Arial">{stars}</text>
  <text x="68" y="112" fill="#a0a0b0" font-size="11" font-family="Arial">Stars ganadas</text>

  <rect x="211" y="75" width="165" height="48" rx="10" fill="#ffffff" fill-opacity="0.08"/>
  <text x="225" y="95" font-size="20">👥</text>
  <text x="255" y="94" fill="#fff" font-size="20" font-weight="bold" font-family="Arial">{followers}</text>
  <text x="255" y="112" fill="#a0a0b0" font-size="11" font-family="Arial">Seguidores</text>

  <rect x="24" y="135" width="165" height="38" rx="10" fill="url(#bar)" fill-opacity="0.9"/>
  <text x="38" y="159" fill="#fff" font-size="13" font-weight="bold" font-family="Arial">📦 {public_repos} Repositorios</text>

  <rect x="211" y="135" width="165" height="38" rx="10" fill="#ffffff" fill-opacity="0.08"/>
  <text x="225" y="159" fill="#fff" font-size="13" font-family="Arial">👀 {following} Siguiendo</text>
</svg>'''

# TARJETA 2 - LENGUAJES BONITA
bars = ""
y = 72
for lang, count in top_langs:
    pct = int(count / total * 100)
    color = COLORS.get(lang, "#8a7cf0")
    bars += f'''
    <circle cx="34" cy="{y}" r="6" fill="{color}"/>
    <text x="48" y="{y+4}" fill="#fff" font-size="13" font-weight="600" font-family="Arial">{lang}</text>
    <text x="356" y="{y+4}" fill="#8a7cf0" font-size="13" font-weight="bold" font-family="Arial" text-anchor="end">{pct}%</text>
    <rect x="24" y="{y+10}" width="332" height="7" rx="10" fill="#2d2d3d"/>
    <rect x="24" y="{y+10}" width="{int(332*pct/100)}" height="7" rx="10" fill="{color}"/>
    '''
    y += 38

svg_langs = f'''<svg width="400" height="230" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg2" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1a0b2e"/>
      <stop offset="100%" stop-color="#0d1117"/>
    </linearGradient>
  </defs>
  <rect width="400" height="230" rx="16" fill="url(#bg2)" stroke="#8a7cf0" stroke-opacity="0.4" stroke-width="1.5"/>
  <text x="24" y="38" fill="#fff" font-size="19" font-weight="bold" font-family="Segoe UI, Arial">Lenguajes más utilizados</text>
  <text x="24" y="58" fill="#8a7cf0" font-size="12" font-family="Arial">En lo que más programas</text>
  {bars}
</svg>'''

open("assets/stats.svg", "w", encoding="utf-8").write(svg_stats)
open("assets/langs.svg", "w", encoding="utf-8").write(svg_langs)
print("Listo bonito!")
