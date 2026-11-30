#!/usr/bin/env python3
"""Monta o e-book (HTML) a partir de src/*.html, injeta diagramas SVG e gera o PDF com Chrome headless.
Uso: python3 build.py [toc.json]"""
import re, json, sys, subprocess, pathlib, random

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
NAVY, BLUE, CYAN, PURPLE, GRAY = "#0B1230", "#2F6BFF", "#19B4FF", "#7B3FF2", "#5B6478"
KIND = {"t": (BLUE, "#EAF1FF"), "a": (PURPLE, "#F2ECFF"), "d": (NAVY, "#EEF0F7"), "h": (GRAY, "#F3F5FB"), "i": ("#0E8FD6", "#E6F6FF")}
LBL = {"t": "GATILHO", "a": "AÇÃO", "d": "DADOS", "h": "HUMANO", "i": "IA"}

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def box(x, y, w, h, kind, title, sub="", tag=True):
    stroke, fill = KIND[kind]
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>']
    ty = y + 20
    if tag:
        out.append(f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-family="Inter" font-size="8" font-weight="800" letter-spacing="1.4" fill="{stroke}">{LBL[kind]}</text>')
        ty = y + 35
    lines = title.split("|")
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x+w/2}" y="{ty+i*14}" text-anchor="middle" font-family="Inter" font-size="11.5" font-weight="700" fill="{NAVY}">{esc(ln)}</text>')
    if sub:
        for j, ln in enumerate(sub.split("|")):
            out.append(f'<text x="{x+w/2}" y="{ty+len(lines)*14+4+j*12}" text-anchor="middle" font-family="Inter" font-size="9" fill="{GRAY}">{esc(ln)}</text>')
    return "".join(out)

def arrow(x1, y1, x2, y2, label="", color="#9AA6C4"):
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.8" marker-end="url(#ah)"/>'
    if label:
        s += f'<text x="{(x1+x2)/2}" y="{(y1+y2)/2-6}" text-anchor="middle" font-family="Inter" font-size="8.5" fill="{GRAY}">{esc(label)}</text>'
    return s

DEFS = '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#9AA6C4"/></marker></defs>'

def flow(steps, W=700, h=92, y=10, gap=26, labels=None, H=None):
    n = len(steps); w = (W - gap * (n - 1) - 4) / n
    parts = [DEFS]
    for i, st in enumerate(steps):
        kind, title, sub = (st + ("",))[:3]
        x = 2 + i * (w + gap)
        parts.append(box(x, y, w, h, kind, title, sub))
        if i < n - 1:
            parts.append(arrow(x + w + 2, y + h / 2, x + w + gap - 2, y + h / 2, (labels or [""] * n)[i]))
    return f'<svg viewBox="0 0 {W} {H or h+2*y}" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def svg_trad_vs_ia():
    W = 700; parts = [DEFS]
    def row(y, label, steps, color):
        parts.append(f'<text x="2" y="{y-8}" font-family="Inter" font-size="9" font-weight="800" letter-spacing="1.5" fill="{color}">{label}</text>')
        n = len(steps); gap = 24; w = (W - gap * (n - 1) - 4) / n
        for i, (k, t, s) in enumerate(steps):
            x = 2 + i * (w + gap)
            parts.append(box(x, y, w, 80, k, t, s))
            if i < n - 1: parts.append(arrow(x + w + 2, y + 40, x + w + gap - 2, y + 40))
    row(22, "AUTOMAÇÃO TRADICIONAL — REGRAS FIXAS", [("t", "Novo e-mail", "chega na caixa"), ("d", "SE assunto contém|“boleto”", ""), ("a", "Mover para|pasta Financeiro", "")], BLUE)
    row(140, "AUTOMAÇÃO INTELIGENTE — REGRAS + IA", [("t", "Novo e-mail", "chega na caixa"), ("i", "IA lê e classifica", "assunto, tom, urgência"), ("a", "Rascunho de|resposta", "gerado pela IA"), ("h", "Você revisa", "e envia")], PURPLE)
    return f'<svg viewBox="0 0 {W} 232" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def svg_llm():
    return flow([("h", "Seu prompt", "texto + contexto"), ("d", "Tokens", "o texto vira|pedaços numéricos"), ("i", "Modelo", "padrões aprendidos|no treinamento"), ("i", "Previsão", "próximo token,|um de cada vez"), ("a", "Resposta", "texto gerado")], H=114)

def svg_spectrum():
    W = 700; parts = [DEFS]
    items = [("Chatbot", "responde mensagens|dentro da conversa", "h"), ("Assistente", "usa arquivos, busca|e integrações sob pedido", "i"), ("Agente", "planeja etapas e usa|ferramentas para agir", "a")]
    w = 205; gap = (W - 3 * w - 4) / 2
    for i, (t, s, k) in enumerate(items):
        x = 2 + i * (w + gap)
        parts.append(box(x, 10, w, 74, k, t, s, tag=False))
        if i < 2: parts.append(arrow(x + w + 2, 47, x + w + gap - 2, 47))
    parts.append(f'<defs><linearGradient id="g1" x1="0" x2="1"><stop offset="0" stop-color="#C9D2EA"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient></defs>')
    parts.append(f'<rect x="2" y="104" width="{W-4}" height="8" rx="4" fill="url(#g1)"/>')
    parts.append(f'<text x="2" y="130" font-family="Inter" font-size="9" fill="{GRAY}">menos autonomia · menos risco</text>')
    parts.append(f'<text x="{W-2}" y="130" text-anchor="end" font-family="Inter" font-size="9" fill="{GRAY}">mais autonomia · mais supervisão necessária</text>')
    return f'<svg viewBox="0 0 {W} 140" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def svg_prompt_anatomy():
    W = 700; parts = []
    blocks = [("CONTEXTO", "Quem é você, qual a situação, para quem é o resultado", BLUE), ("OBJETIVO", "O que você quer alcançar no final", "#3D5CF5"), ("TAREFA", "A ação concreta que a IA deve executar", "#5B4DF3"), ("FORMATO", "Como a resposta deve ser entregue (tabela, lista, tamanho)", PURPLE), ("RESTRIÇÕES", "O que evitar, limites, tom, o que fazer se faltar informação", "#4A5470")]
    for i, (t, d, c) in enumerate(blocks):
        y = 6 + i * 40
        parts.append(f'<rect x="2" y="{y}" width="130" height="32" rx="7" fill="{c}"/>')
        parts.append(f'<text x="67" y="{y+20}" text-anchor="middle" font-family="Inter" font-size="10" font-weight="800" letter-spacing="1.2" fill="#fff">{t}</text>')
        parts.append(f'<rect x="140" y="{y}" width="{W-142}" height="32" rx="7" fill="#F3F5FB" stroke="#DCE1EC"/>')
        parts.append(f'<text x="154" y="{y+20}" font-family="Inter" font-size="10.5" fill="{NAVY}">{esc(d)}</text>')
    return f'<svg viewBox="0 0 {W} 206" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def svg_webhook():
    return flow([("t", "Sistema A", "algo acontece|(ex.: pagamento)"), ("d", "Requisição HTTP", "dados enviados|para uma URL"), ("i", "URL do webhook", "na plataforma de|automação"), ("a", "Ações", "planilha, e-mail,|mensagem")], labels=["envia", "chega em", "dispara"], H=114)

def svg_workflow():
    return flow([("t", "Gatilho", "novo formulário|respondido"), ("d", "Filtro", "só se “Urgente”|= Sim"), ("a", "Ação 1", "registrar na|planilha"), ("a", "Ação 2", "avisar por|e-mail")], H=114)

def svg_forms():
    return flow([("h", "Pessoa responde", "Google Forms"), ("t", "Envio da resposta", "evento que inicia|o fluxo"), ("d", "Nova linha", "Google Sheets|(planilha vinculada)"), ("a", "Notificação", "e-mail para|o responsável")], H=114)

def svg_pedidos():
    return flow([("h", "Cliente faz pedido", "formulário ou|atendente"), ("d", "Planilha Pedidos", "status: Novo"), ("i", "IA resume o dia", "prompt com a|exportação"), ("a", "Ações", "produção, entrega,|aviso ao cliente")], H=114)

def svg_agent():
    W = 700; parts = [DEFS]
    cx, cy, r = 250, 150, 105
    import math
    nodes = [("Objetivo", "o que você pediu", "h"), ("Planejar", "dividir em etapas", "i"), ("Agir", "usar ferramentas", "a"), ("Observar", "ler o resultado", "d"), ("Revisar", "deu certo?", "i")]
    pos = []
    for i in range(5):
        ang = -math.pi / 2 + i * 2 * math.pi / 5
        pos.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    for i in range(5):
        x1, y1 = pos[i]; x2, y2 = pos[(i + 1) % 5]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        parts.append(arrow(x1 + dx / L * 48, y1 + dy / L * 30, x2 - dx / L * 50, y2 - dy / L * 32))
    for (x, y), (t, s, k) in zip(pos, nodes):
        parts.append(box(x - 58, y - 25, 116, 50, k, t, s, tag=False).replace(f'y="{y-25+20}"', f'y="{y-3}"'))
    # painel lateral
    parts.append(f'<rect x="440" y="40" width="256" height="220" rx="10" fill="#F2ECFF" stroke="{PURPLE}" stroke-width="1.4"/>')
    parts.append(f'<text x="458" y="66" font-family="Inter" font-size="9" font-weight="800" letter-spacing="1.4" fill="{PURPLE}">PONTOS DE CONTROLE HUMANO</text>')
    for j, t in enumerate(["Definir o objetivo e os limites", "Liberar só as permissões necessárias", "Aprovar ações irreversíveis|(enviar, pagar, apagar)", "Conferir o resultado final"]):
        yy = 94 + j * 42
        parts.append(f'<circle cx="466" cy="{yy-4}" r="9" fill="{PURPLE}"/><text x="466" y="{yy}" text-anchor="middle" font-family="Inter" font-size="9" font-weight="700" fill="#fff">{j+1}</text>')
        for k2, ln in enumerate(t.split("|")):
            parts.append(f'<text x="484" y="{yy+k2*13}" font-family="Inter" font-size="10" fill="{NAVY}">{esc(ln)}</text>')
    return f'<svg viewBox="0 0 {W} 290" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def svg_projeto():
    W = 700; parts = [DEFS]
    top = [("h", "Cliente agenda", "Google Forms"), ("d", "Aba Respostas", "Google Sheets"), ("d", "Aba Painel", "fórmulas e status")]
    n = 3; gap = 40; w = (W - gap * 2 - 4) / 3
    for i, (k, t, s) in enumerate(top):
        x = 2 + i * (w + gap)
        parts.append(box(x, 10, w, 82, k, t, s))
        if i < 2: parts.append(arrow(x + w + 2, 51, x + w + gap - 2, 51))
    bot = [("a", "E-mail ao dono", "notificação nativa|ou Apps Script"), ("i", "Resumo semanal", "IA analisa a|exportação"), ("h", "Você decide", "confirma, ajusta|e responde")]
    for i, (k, t, s) in enumerate(bot):
        x = 2 + i * (w + gap)
        parts.append(box(x, 140, w, 82, k, t, s))
        if i < 2: parts.append(arrow(x + w + 2, 181, x + w + gap - 2, 181))
    x0 = 2 + w / 2
    parts.append(arrow(2 + (w + gap) * 1 + w / 2, 94, x0 + 20, 138, ""))
    parts.append(arrow(2 + (w + gap) * 2 + w / 2, 94, 2 + (w + gap) + w / 2, 138, ""))
    return f'<svg viewBox="0 0 {W} 232" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def svg_processo():
    steps = ["Problema", "Objetivo", "Ferramentas", "Planejar", "Construir", "Testar", "Corrigir", "Documentar"]
    W = 700; parts = [DEFS]; w = 74; gap = (W - 8 * w - 4) / 7
    for i, s in enumerate(steps):
        x = 2 + i * (w + gap)
        c = [BLUE, "#3D5CF5", "#4E56F4", "#5B4DF3", "#6847F3", PURPLE, "#6A3AD6", NAVY][i]
        parts.append(f'<rect x="{x}" y="8" width="{w}" height="56" rx="8" fill="{c}"/>')
        parts.append(f'<text x="{x+w/2}" y="30" text-anchor="middle" font-family="Inter" font-size="15" font-weight="800" fill="#fff">{i+1}</text>')
        parts.append(f'<text x="{x+w/2}" y="50" text-anchor="middle" font-family="Inter" font-size="8.8" font-weight="600" fill="#fff">{s}</text>')
        if i < 7: parts.append(arrow(x + w + 1, 36, x + w + gap - 1, 36))
    return f'<svg viewBox="0 0 {W} 72" xmlns="http://www.w3.org/2000/svg">{"".join(parts)}</svg>'

def opener_art(seed):
    rnd = random.Random(seed); pts = [(rnd.uniform(20, 340), rnd.uniform(20, 340)) for _ in range(14)]
    s = []
    for i, (x, y) in enumerate(pts):
        for (x2, y2) in pts[i + 1:]:
            if (x - x2) ** 2 + (y - y2) ** 2 < 120 ** 2:
                s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#2F6BFF" stroke-opacity=".35" stroke-width="1"/>')
    for i, (x, y) in enumerate(pts):
        c = CYAN if i % 3 else PURPLE
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 + (i % 4)}" fill="{c}" fill-opacity=".85"/>')
    return f'<svg viewBox="0 0 360 360" xmlns="http://www.w3.org/2000/svg">{"".join(s)}</svg>'

def cover_bg():
    rnd = random.Random(7); W, H = 794, 1123
    s = [f'<defs><radialGradient id="rg" cx=".85" cy=".1" r=".9"><stop offset="0" stop-color="#3A2A9E"/><stop offset=".45" stop-color="#141E4A"/><stop offset="1" stop-color="#0B1230"/></radialGradient>'
         f'<linearGradient id="lg" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient></defs>',
         f'<rect width="{W}" height="{H}" fill="url(#rg)"/>']
    pts = [(rnd.uniform(330, 790), rnd.uniform(40, 560)) for _ in range(34)]
    for i, (x, y) in enumerate(pts):
        for (x2, y2) in pts[i + 1:]:
            d = (x - x2) ** 2 + (y - y2) ** 2
            if d < 110 ** 2:
                s.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#5B8CFF" stroke-opacity=".28" stroke-width="1"/>')
    for i, (x, y) in enumerate(pts):
        s.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{2.5 + (i % 5)}" fill="{CYAN if i % 4 else "#A47CFF"}" fill-opacity=".9"/>')
    # fluxo estilizado
    for k, y in enumerate([640, 700]):
        pass
    s.append(f'<rect x="0" y="{H-10}" width="{W}" height="10" fill="url(#lg)"/>')
    return f'<svg class="bg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">{"".join(s)}</svg>'

SVGS = {"trad_vs_ia": svg_trad_vs_ia, "llm": svg_llm, "spectrum": svg_spectrum, "prompt": svg_prompt_anatomy,
        "webhook": svg_webhook, "workflow": svg_workflow, "forms": svg_forms, "pedidos": svg_pedidos,
        "agent": svg_agent, "projeto": svg_projeto, "processo": svg_processo, "cover": cover_bg}

def main():
    toc = json.loads(pathlib.Path(sys.argv[1]).read_text()) if len(sys.argv) > 1 else {}
    body = "".join(p.read_text() for p in sorted(SRC.glob("*.html")))
    body = re.sub(r"\{\{svg:(\w+)\}\}", lambda m: SVGS[m.group(1)](), body)
    body = re.sub(r"\{\{art:(\d+)\}\}", lambda m: opener_art(int(m.group(1))), body)
    body = re.sub(r"\{\{p:(\w+)\}\}", lambda m: str(toc.get(m.group(1), "—")), body)
    css = (ROOT / "style.css").read_text()
    html = f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Automação Inteligente: Trabalhe Menos com IA — MATHZ</title><style>{css}</style></head><body>{body}</body></html>'
    (ROOT / "ebook.html").write_text(html)
    out = ROOT / "ebook.pdf"
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out}", f"file://{ROOT/'ebook.html'}"], check=True, capture_output=True)
    print("ok", out)

if __name__ == "__main__":
    main()
