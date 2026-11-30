# Prompts utilizados na elaboração do e-book

**Projeto:** Automação Inteligente: Trabalhe Menos com IA — MATHZ
**Autor:** Matheus Candido
**Data de produção:** 30/11/2026

## Como este e-book foi produzido (transparência)

Todo o e-book foi produzido em **uma única sessão** com o assistente **Claude (Anthropic)**, modelo Claude Opus 5.5, operando em modo agente: com busca na web, leitura de páginas, escrita de arquivos e execução de comandos num ambiente de trabalho na nuvem.

Não houve uma sequência de vários prompts separados para cada etapa. O autor enviou **um prompt mestre** (reproduzido abaixo) e o assistente executou planejamento, pesquisa, redação, revisão, criação visual e diagramação a partir dele. Para não afirmar o uso de prompts que não existiram, este arquivo registra:

1. o prompt mestre, que é o prompt efetivamente utilizado;
2. as consultas de pesquisa que o assistente de fato executou;
3. as decisões de cada etapa (planejamento, redação, revisão, visual e diagramação), que derivam do prompt mestre e não de prompts adicionais.

Nenhuma outra ferramenta de IA (ChatGPT, Gemini, geradores de imagem etc.) foi usada na produção. Os diagramas foram desenhados em SVG por código, sem geração de imagens por IA.

---

## 1. Planejamento

### Prompt efetivamente utilizado (prompt mestre, resumido)

O prompt completo foi enviado como arquivo de texto. Seus principais blocos foram:

```text
# PROJETO: CRIAÇÃO COMPLETA DE E-BOOK — MATHZ
Quero que você atue como uma equipe editorial completa (especialista em IA e automação,
pesquisador técnico, redator educacional, designer editorial, diagramador e especialista
em documentação/GitHub). Sua missão é DESENVOLVER E ENTREGAR um e-book completo [...]

Título: AUTOMAÇÃO INTELIGENTE: TRABALHE MENOS COM IA
Subtítulo: Como usar ferramentas de Inteligência Artificial para automatizar tarefas e
processos do dia a dia.
Autor: Matheus Candido | Marca: MATHZ
Público-alvo: iniciantes em tecnologia e IA, estudantes, profissionais e pequenos empreendedores.

Diretrizes: 30 a 40 páginas; conteúdo original e aprofundado; explicar termos técnicos;
exemplos reais; passo a passo; diferenciar gratuito e pago; não inventar funcionalidades,
preços, estatísticas ou integrações; verificar em documentação oficial; incluir referências.

Estrutura obrigatória: capítulos 1 a 10 + conclusão (com os tópicos de cada um).
Elementos visuais: paleta azul-marinho, azul elétrico, roxo, branco e cinza; capa,
apresentação, sumário, aberturas de capítulo, diagramas, fluxogramas, quadros de dicas,
tabelas, exercícios, glossário e referências.

Materiais complementares: prompts.md, README.md, artigo.md, referencias.md,
na estrutura mathz-automacao-inteligente/.
Não invente que publicou no GitHub ou o artigo.
Comece agora a execução do projeto completo.
```

**Decisões de planejamento tomadas pelo assistente a partir desse prompt:**
- Verificar primeiro, nas fontes oficiais, os fatos sujeitos a mudança (planos e limites).
- Usar Google Forms + Google Sheets como base dos tutoriais por serem gratuitos e aceitos pelas três plataformas.
- Produzir o PDF a partir de HTML/CSS, com diagramas em SVG, para controle total da identidade visual.

## 2. Pesquisa

Consultas de busca na web **efetivamente executadas** durante a produção:

| # | Consulta | Finalidade |
|---|----------|-----------|
| 1 | `Make.com pricing free plan credits operations` | Limites do plano gratuito do Make |
| 2 | `Zapier free plan tasks per month two-step Zaps` | Limites do plano Free do Zapier |
| 3 | `n8n Sustainable Use License self-hosted community edition` | Licença e condições do n8n |
| 4 | `Google Forms get email notifications for new responses link to Sheets support` | Recursos nativos do Forms |
| 5 | `ChatGPT plans Free Plus Pro pricing OpenAI` | Planos do ChatGPT |
| 6 | `Claude plans Free Pro Max support.claude.com` | Planos do Claude |
| 7 | `Google Gemini app plans Google AI Pro free` | Planos do Gemini |
| 8 | `LGPD Lei 13.709/2018 planalto texto` | Texto oficial da LGPD |
| 9 | `support.google.com docs choose where to save form responses Google Sheets` | Vincular Forms ao Sheets |
| 10 | `Zapier Google Forms integration new form response trigger premium` | Gatilho do Google Forms no Zapier |
| 11 | `Make Google Forms app watch responses module help` | Módulo do Google Forms no Make |
| 12 | `Google Apps Script quotas email recipients per day consumer account` | Cotas do Apps Script |
| 13 | `Google Sheets notification rules "Notify me when" changes are made` | Notificações do Sheets |
| 14 | `ANPD guia agentes de tratamento LGPD gov.br` | Guias da ANPD |
| 15 | `Model Context Protocol introduction open protocol modelcontextprotocol.io` | Definição de MCP |
| 16 | `Gmail help create email templates advanced settings support.google.com` | Modelos do Gmail |
| 17 | `Apps Script installable triggers on form submit spreadsheet event object namedValues` | Validar o script do tutorial |
| 18 | `gemini.google subscriptions Google AI plans compare Brasil` | URL oficial dos planos Gemini |

Também foram feitas leituras diretas (fetch) de páginas para confirmar URLs (documentação de eventos do Apps Script e guia da ANPD).

**Critério adotado:** só entraram no e-book como "fato" as informações encontradas em páginas oficiais. Dados vistos apenas em blogs de terceiros foram descartados ou reformulados como recomendação para o leitor verificar o próprio plano.

## 3. Redação

Não houve prompts adicionais de redação. As regras aplicadas, todas vindas do prompt mestre, foram:
- PT-BR claro e acessível; todo termo técnico explicado antes do uso.
- Separação visual entre **FATO**, **RECOMENDAÇÃO** e **EXEMPLO HIPOTÉTICO**.
- Nenhuma promessa de ganho financeiro ou de produtividade; os exercícios pedem que o próprio leitor meça os resultados.
- Estudos de caso explicitamente marcados como fictícios.

## 4. Revisão

Revisão feita pelo próprio assistente durante a sessão, sem prompt separado:
- Correção de uma afirmação sobre webhooks no Zapier que vinha de fonte não oficial; o texto passou a orientar a conferência na página de preços.
- Troca de um link genérico do Gemini por uma URL confirmada em busca.
- Conferência de fórmulas do Google Sheets no padrão brasileiro (ponto e vírgula, nomes em português).
- Conferência do script Apps Script com a documentação de eventos (`e.namedValues`).

> Recomendação ao autor: fazer uma revisão humana final de ortografia e testar o tutorial do Capítulo 6 na própria conta antes de publicar.

## 5. Criação visual

Sem geração de imagens por IA. Decisões aplicadas:
- Paleta: azul-marinho `#0B1230`, azul elétrico `#2F6BFF`, ciano `#19B4FF`, roxo `#7B3FF2`, textos em grafite e cinza.
- Tipografia: Inter (texto) e DejaVu Sans Mono (código e prompts).
- Capa e aberturas de capítulo com rede abstrata de "nós e conexões" gerada por código, remetendo a fluxos de automação.
- 11 diagramas SVG (fluxos, ciclo do agente, anatomia do prompt), salvos em `assets/`.

## 6. Diagramação

- HTML + CSS com regras de impressão (`@page`, A4, rodapé com marca e número de página).
- PDF gerado com Google Chrome em modo headless.
- Sumário com números de página calculados em duas passagens (gera o PDF, localiza o início de cada capítulo e gera de novo).
- Código-fonte da diagramação em `assets/fonte-diagramacao/` (`build.py`, `style.css`, `src/`).

---

## Prompts ensinados no e-book (não usados na produção)

Os prompts dos Capítulos 4, 5, 7 e 10 são **modelos didáticos para o leitor**. Eles não foram usados para produzir o e-book.
