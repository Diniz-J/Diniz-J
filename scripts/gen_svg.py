# -*- coding: utf-8 -*-
# Gera um SVG de terminal estilizado para o README de perfil.
from html import escape

# Tema (Tokyo Night-ish)
BG      = "#1a1b26"
BAR     = "#16161e"
DOT_R   = "#ff5f56"
DOT_Y   = "#ffbd2e"
DOT_G   = "#27c93f"
GREEN   = "#9ece6a"  # user diniz@dev
BLUE    = "#7aa2f7"  # path ~ / arrow / link
MUTE    = "#565f89"  # simbolos : $ / tech line
CYAN    = "#7dcfff"  # comando / nome de projeto
YELL    = "#e0af68"  # argumento / path do comando
PURP    = "#bb9af7"  # variavel $ROLE
OUT     = "#a9b1d6"  # saida normal
TITLEFG = "#787c99"

FS = 15            # font-size
LH = 26            # line-height
CW = 9.0           # char-width aproximado (mono)
PADX = 24
BAR_H = 44
TOP = BAR_H + 22   # inicio do texto

def P():
    # segmentos do prompt
    return [("diniz@dev", GREEN), (":", MUTE), ("~", BLUE), ("$ ", MUTE)]

rows = []  # cada row = lista de (texto, cor, bold, underline)

def add(segs):
    norm = []
    for s in segs:
        t = s[0]; c = s[1]
        bold = s[2] if len(s) > 2 else False
        und  = s[3] if len(s) > 3 else False
        norm.append((t, c, bold, und))
    rows.append(norm)

def blank():
    rows.append([])

def cmd(extra):
    add([(t, c) for (t, c) in P()] + extra)

def out(text, color=OUT):
    add([(text, color)])

# --- conteudo ---
cmd([("whoami", CYAN)])
out("Rodrigo Diniz · backend & infra dev who ships and keeps it running")
blank()
cmd([("echo ", CYAN), ("$ROLE", PURP)])
out("backend & infrastructure engineer · devops enthusiast")
blank()
cmd([("cat ", CYAN), ("about/description", YELL)])
out("Building production APIs and AWS infrastructure.")
out("Go-first mindset with clean architecture, async patterns,")
out("systems that dont break at 3am.")
blank()
cmd([("cat ", CYAN), ("about/focus", YELL)])
out("Scalable REST APIs · Observability · Cloud Infrastructure")
blank()
cmd([("cat ", CYAN), ("stack/languages", YELL)])
out("Go · Python · PHP")
blank()
cmd([("cat ", CYAN), ("stack/frameworks", YELL)])
out("Fiber · Gin · Mux · Django · FastAPI · Slim")
blank()
cmd([("cat ", CYAN), ("stack/databases", YELL)])
out("PostgreSQL · MySQL · MongoDB")
blank()
cmd([("cat ", CYAN), ("stack/infrastructure", YELL)])
out("AWS · Oracle · Digital Ocean · Docker · Kubernetes · Terraform · Ansible")
blank()
cmd([("cat ", CYAN), ("stack/observability", YELL)])
out("Grafana · Loki · Prometheus · SonarQube · Sentry")
blank()
cmd([("cat ", CYAN), ("stack/ml", YELL)])
out("PyTorch · Transformer architecture · tiktoken · BPE tokenization · nanoGPT")
blank()
cmd([("ls ", CYAN), ("projects/", YELL)])

projects = [
    ("CRM-Terreiro",
     "Terreiro management API (members, events, attendance) on a modular layered Go backend.",
     "Go · Fiber v2 · MySQL · Docker",
     "github.com/Diniz-J/CRM-Terreiro"),
    ("Diario-Escolar",
     "Full-stack school SaaS with payment gateway, audit log and a read-only guardian portal.",
     "Django · DRF · PostgreSQL · React · TypeScript",
     "github.com/Diniz-J/Diario-Escolar"),
    ("homelab",
     "Self-hosted k3s lab on Oracle Cloud Free Tier, provisioned with Terraform + Ansible via GitOps.",
     "Terraform · Ansible · k3s · GitOps",
     "github.com/Diniz-J/homelab"),
    ("whatsbot_ia",
     "Multi-tenant WhatsApp SaaS — rule-based bot or grounded LLM, switched per tenant by config.",
     "Python · Django · Celery · Redis · PostgreSQL · WhatsApp Cloud API",
     "github.com/Diniz-J/whatsbot_ia"),
    ("estrofe_lm",
     "Decoder-only GPT (~18M params) trained from scratch on Brazilian song lyrics.",
     "Python · PyTorch · tiktoken · Transformer",
     "github.com/Diniz-J/estrofe_lm"),
    ("lunna-speak",
     "Offline BR-Portuguese voice dictation desktop app — local whisper.cpp, nothing leaves the machine.",
     "Go · Wails · whisper.cpp",
     "github.com/Diniz-J/lunna-speak"),
]
for i, (name, desc, tech, link) in enumerate(projects):
    add([("→ ", BLUE), (name, CYAN, True)])
    out("  " + desc)
    out("  " + tech, MUTE)
    add([("  " + link, BLUE)])
    if i != len(projects) - 1:
        blank()

blank()
cmd([("cat ", CYAN), ("contact.txt", YELL)])
out("LinkedIn : linkedin.com/in/rodrigo-diniz-junior/")
out("GitHub   : github.com/Diniz-J")
blank()
add([(t, c) for (t, c) in P()] + [("█", OUT)])

# --- dimensoes ---
def rowlen(r):
    return sum(len(t) for (t, c, b, u) in r)

maxchars = max((rowlen(r) for r in rows), default=40)
W = int(PADX * 2 + maxchars * CW) + 8
H = int(TOP + len(rows) * LH + 16)

# --- emissao ---
parts = []
parts.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">')
parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" rx="10" fill="{BG}"/>')
parts.append(f'<rect x="0" y="0" width="{W}" height="{BAR_H}" rx="10" fill="{BAR}"/>')
parts.append(f'<rect x="0" y="{BAR_H-10}" width="{W}" height="10" fill="{BAR}"/>')
parts.append(f'<circle cx="22" cy="22" r="6" fill="{DOT_R}"/>')
parts.append(f'<circle cx="42" cy="22" r="6" fill="{DOT_Y}"/>')
parts.append(f'<circle cx="62" cy="22" r="6" fill="{DOT_G}"/>')
parts.append(f'<text x="{W/2}" y="27" text-anchor="middle" font-size="13" fill="{TITLEFG}">diniz@dev: ~</text>')

y = TOP
for r in rows:
    if r:
        segs = []
        for (t, c, b, u) in r:
            attrs = f' fill="{c}"'
            if b:
                attrs += ' font-weight="700"'
            if u:
                attrs += ' text-decoration="underline"'
            segs.append(f'<tspan{attrs}>{escape(t)}</tspan>')
        parts.append(f'<text x="{PADX}" y="{y}" font-size="{FS}" xml:space="preserve">{"".join(segs)}</text>')
    y += LH

parts.append('</svg>')
open("terminal.svg", "w", encoding="utf-8").write("\n".join(parts))
print(f"terminal.svg gerado: {W}x{H}, {len(rows)} linhas")
