# Como criei um e-book sobre automação com IA usando IA, e o que aprendi no processo

*Por Matheus Candido · MATHZ*

> **Status:** rascunho pronto para revisão e publicação. Antes de publicar, revise o tom, inclua o link do repositório e, se quiser, adicione prints do processo.

---

## O ponto de partida

Muita gente já ouviu que "a IA vai automatizar tudo", mas pouca gente sabe por onde começar. E quem tenta costuma esbarrar em dois problemas: conteúdo técnico demais para iniciantes, ou conteúdo raso, cheio de promessas do tipo "ganhe horas por semana" sem explicar como.

Foi daí que nasceu o **Automação Inteligente: Trabalhe Menos com IA**, um e-book gratuito para iniciantes, estudantes, profissionais e pequenos empreendedores que querem automatizar tarefas do dia a dia **sem programar**.

## O objetivo do projeto

Eu queria um material que **ensinasse de verdade**: explicasse os conceitos, mostrasse as ferramentas com honestidade (inclusive limites dos planos gratuitos) e terminasse com o leitor tendo uma automação funcionando. Por isso, o e-book se apoia em três pilares:

1. **Entender:** o que é automação, como a IA generativa funciona e qual é a diferença entre chatbot, assistente e agente.
2. **Fazer:** prompts comentados, sete automações do dia a dia e um tutorial Google Forms → Google Sheets com notificação por e-mail em três níveis de dificuldade.
3. **Fazer com responsabilidade:** LGPD, permissões, riscos de integrações e alucinações da IA.

## O processo de criação com IA

O e-book foi produzido com o **Claude**, assistente de IA da Anthropic, trabalhando como agente: ele podia pesquisar na web, ler documentação, escrever arquivos e gerar o PDF.

Em vez de pedir "escreva um e-book sobre automação", escrevi um **briefing completo**, como se estivesse contratando uma equipe editorial. Ele definia o público, os capítulos obrigatórios, a identidade visual, os arquivos de entrega e, principalmente, as **regras de qualidade**:

- não inventar funcionalidades, preços, estatísticas ou links;
- verificar informações em documentação oficial;
- separar fatos, recomendações e exemplos hipotéticos;
- não prometer ganhos financeiros ou de produtividade sem evidência.

Com esse briefing, o trabalho seguiu estas etapas:

**1. Pesquisa nas fontes oficiais.** Antes de escrever, a IA consultou as páginas de preços e as centrais de ajuda de ChatGPT, Claude, Gemini, Make, Zapier e n8n, a documentação do Google Forms, Sheets e Apps Script e o texto da LGPD no site do Planalto. Tudo ficou registrado com data de acesso.

**2. Redação com etiquetas.** Cada informação no texto aparece marcada como **FATO** (verificado), **RECOMENDAÇÃO** (opinião baseada em boas práticas) ou **EXEMPLO HIPOTÉTICO**. Isso deixa claro para o leitor o que é dado e o que é sugestão.

**3. Design e diagramação.** O layout foi feito em HTML e CSS e convertido em PDF. A capa, as aberturas de capítulo e os 11 diagramas de workflow foram desenhados em SVG por código, na paleta azul-marinho, azul elétrico e roxo, sem geração de imagens por IA.

**4. Revisão.** Durante a revisão, algumas afirmações que só apareciam em blogs de terceiros foram retiradas ou reformuladas. Por exemplo, em vez de afirmar que um recurso estava indisponível num plano, o texto passou a orientar o leitor a conferir na página oficial.

## Ferramentas utilizadas

- **Claude (Anthropic):** pesquisa, redação, revisão, diagramas e diagramação.
- **HTML, CSS e SVG:** layout e elementos visuais.
- **Google Chrome em modo headless:** geração do PDF.
- **GitHub:** organização e publicação do projeto, com README, prompts e referências.

No conteúdo do e-book, as ferramentas ensinadas são ChatGPT, Claude, Gemini, Make, Zapier, n8n, Google Sheets, Google Forms e Google Apps Script.

## Principais aprendizados

**1. O briefing é o produto.** A qualidade do resultado dependeu muito mais da clareza das instruções do que da ferramenta. O mesmo princípio que o e-book ensina no capítulo de prompts (contexto, objetivo, tarefa, formato e restrições) valeu para produzir o próprio e-book.

**2. Regras de honestidade precisam estar escritas.** Pedir explicitamente para não inventar dados e para separar fato de opinião mudou o resultado. Sem isso, é fácil um texto parecer confiável sem ser.

**3. Ferramentas mudam o tempo todo.** Durante a pesquisa ficou claro que planos, limites e até os nomes das unidades de cobrança mudam com frequência. Por isso o e-book traz a data de verificação e orienta o leitor a sempre conferir a página oficial.

**4. Começar simples é mais poderoso.** O tutorial principal resolve o problema só com recursos nativos e gratuitos do Google. Plataformas como Zapier e Make entram como um próximo nível, não como requisito.

**5. A IA acelera, mas o critério continua humano.** A IA fez em uma sessão o que levaria semanas, mas as decisões de escopo, o tom e a revisão final continuam sendo responsabilidade do autor.

## Para quem é o e-book

Se você nunca automatizou nada, o e-book começa do zero. Se já usa IA no dia a dia, os capítulos sobre prompts para automação, agentes e segurança devem ser úteis. E, se você tem um pequeno negócio, os estudos de caso mostram o raciocínio de implementação passo a passo.

## Onde encontrar

- 📘 **E-book (PDF) e repositório:** [inserir link do repositório no GitHub]
- 💬 Comentários e sugestões são muito bem-vindos.

---

*Matheus Candido é biólogo, pós-graduado em Biotecnologia e está em transição para a área de tecnologia, com foco em dados, automação e IA.*

<!-- Sugestão de tags: #InteligenciaArtificial #Automacao #NoCode #IA #Produtividade #DIO -->
