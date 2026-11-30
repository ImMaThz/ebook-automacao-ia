<p align="center">
  <img src="assets/capa.png" alt="Capa do e-book Automação Inteligente: Trabalhe Menos com IA" width="320">
</p>

<h1 align="center">Automação Inteligente: Trabalhe Menos com IA</h1>
<p align="center"><b>Como usar ferramentas de Inteligência Artificial para automatizar tarefas e processos do dia a dia.</b><br>
E-book educacional · <b>MATHZ</b> · por Matheus Candido</p>

---

## 📘 Apresentação

E-book em português (PT-BR), com **46 páginas**, que ensina pessoas sem conhecimento técnico a entender, usar e montar automações com ferramentas de inteligência artificial, sem precisar programar. São 10 capítulos, exercícios práticos, tutoriais passo a passo, três estudos de caso hipotéticos e um projeto final completo.

👉 **[Baixar o e-book (PDF)](ebook/automacao-inteligente-mathz.pdf)**

## 🎯 Objetivo

Ensinar iniciantes a:
- identificar tarefas que valem a pena automatizar;
- escrever bons prompts (contexto, objetivo, tarefa, formato e restrições);
- montar workflows com gatilhos e ações em Google Forms, Google Sheets, Zapier, Make e n8n;
- usar IA com responsabilidade: privacidade, LGPD, permissões e revisão humana.

## 👥 Público-alvo

Iniciantes em tecnologia e IA, estudantes, profissionais de qualquer área e pequenos empreendedores.

## 🗂️ Conteúdo

| Cap. | Tema |
|------|------|
| 1 | O que é automação inteligente? |
| 2 | Como a IA pode trabalhar por você |
| 3 | Conhecendo as principais ferramentas (ChatGPT, Claude, Gemini, Make, Zapier, n8n, Sheets, Forms) |
| 4 | Engenharia de prompts para automação (6 prompts comentados) |
| 5 | Automatizando tarefas do dia a dia (7 automações reproduzíveis) |
| 6 | Criando automações sem programar + tutorial Google Forms → Sheets com notificação |
| 7 | IA aplicada aos negócios + 3 estudos de caso hipotéticos |
| 8 | Agentes de IA e automações avançadas |
| 9 | Segurança, privacidade e responsabilidade (LGPD) |
| 10 | Projeto final: central de agendamentos com Forms, Sheets, e-mail e IA |
| — | Conclusão com plano de estudos de 30 dias, glossário e referências |

## 🛠️ Tecnologias e ferramentas utilizadas

**Na produção do e-book**
- **Claude (Anthropic), modelo Claude Opus 5.5**: pesquisa nas fontes oficiais, redação, revisão, criação dos diagramas e diagramação, em uma sessão de agente. Detalhes em [`prompts/prompts.md`](prompts/prompts.md).
- **HTML + CSS** (regras de impressão `@page`) para a diagramação.
- **SVG gerado por Python** para capa, aberturas e diagramas.
- **Google Chrome (headless)** para gerar o PDF.
- **Poppler (pdftotext/pdftoppm)** para conferir páginas e montar o sumário.

**Ferramentas ensinadas no conteúdo**
ChatGPT · Claude · Google Gemini · Make · Zapier · n8n · Google Sheets · Google Forms · Google Apps Script

## 📁 Estrutura do repositório

```
mathz-automacao-inteligente/
├── README.md
├── ebook/
│   └── automacao-inteligente-mathz.pdf
├── prompts/
│   └── prompts.md
├── artigo/
│   └── artigo.md
├── referencias/
│   └── referencias.md
└── assets/
    ├── capa.png
    ├── fig-*.svg                  # 11 diagramas usados no e-book
    └── fonte-diagramacao/         # código-fonte para regenerar o PDF
        ├── build.py
        ├── style.css
        └── src/                   # capítulos em HTML
```

## 🔄 Processo de desenvolvimento

1. **Planejamento**: leitura do briefing completo e definição da estratégia (Forms + Sheets como base gratuita dos tutoriais).
2. **Pesquisa**: verificação de planos, limites e recursos nas páginas oficiais de cada ferramenta e no texto da LGPD (lista em [`referencias/referencias.md`](referencias/referencias.md)).
3. **Redação**: capítulos escritos com etiquetas que separam **fato**, **recomendação** e **exemplo hipotético**.
4. **Criação visual**: paleta azul-marinho, azul elétrico e roxo; diagramas de workflow em SVG.
5. **Diagramação**: HTML/CSS para A4 e PDF via Chrome; sumário com páginas calculadas automaticamente.
6. **Revisão**: correção de afirmações sem fonte oficial, checagem de fórmulas no padrão brasileiro e validação do script do tutorial na documentação.

### Regenerar o PDF

Requer Python 3 e Google Chrome instalados:

```bash
cd assets/fonte-diagramacao
python3 build.py            # 1ª passagem
# (opcional) atualize toc.json com as páginas de cada capítulo
python3 build.py toc.json   # 2ª passagem com o sumário numerado
```

## 📰 Artigo publicado

- Link do artigo: **[inserir o link do artigo publicado aqui]**
- Texto-base do artigo: [`artigo/artigo.md`](artigo/artigo.md)

## ⚠️ Avisos

- Planos, preços e limites das ferramentas foram verificados em **30/11/2026** e podem mudar.
- Os estudos de caso são **fictícios** e servem apenas para fins didáticos.
- Este material não substitui orientação jurídica sobre LGPD.

## 🙌 Créditos e referências

- **Autor:** Matheus Candido · **Marca:** MATHZ · GitHub: [@ImMaThz](https://github.com/ImMaThz)
- **Produção com IA:** Claude (Anthropic)
- **Referências:** 29 fontes oficiais listadas em [`referencias/referencias.md`](referencias/referencias.md) e no Apêndice B do e-book.
- Marcas citadas (ChatGPT, Claude, Gemini, Make, Zapier, n8n, Google Sheets, Google Forms) pertencem aos seus respectivos donos. Este projeto não tem vínculo comercial com elas.
