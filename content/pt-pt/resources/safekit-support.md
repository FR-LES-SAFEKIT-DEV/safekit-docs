---
title: "Suporte SafeKit e assistente de IA"
canonical: "https://safekit.eviden.com/pt-pt/resources/safekit-support/"
description: "Obtenha ajuda SafeKit através de um assistente de IA ou do servidor SafeKit MCP. Saiba mais sobre suporte, relatórios de incidentes, formação e certificação."
category: "resources"
lang: "pt-pt"
topics: "Utilizar o SafeKit com um assistente de IA, Utilizar o servidor MCP SafeKit, Suporte e manutenção padrão, Programa gratuito de formação e certificação"
hashpart: "ai-support, mcp-server, standard-support, training"
image: "/images/en/safekit-support.jpg"
display_image: "/images/en/safekit-support.webp"
image_alt: "Suporte SafeKit assistido por IA: um assistente de IA analisa um snapshot do cluster, além do suporte e da manutenção padrão"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "WebPage"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
---

# Suporte SafeKit e assistente de IA {#safekit-support-and-ai-assistant}

<div class="hero">

<div class="hero-copy">

Obtenha ajuda para o SafeKit através de um assistente de IA ou do servidor MCP SafeKit. Saiba mais sobre o suporte, a comunicação de incidentes, a formação online gratuita e a certificação.

</div>

![Suporte SafeKit assistido por IA: um assistente de IA analisa um snapshot do cluster, além do suporte e da manutenção padrão](/images/en/safekit-support.webp)

</div>

## 🤖 Utilizar o SafeKit com um assistente de IA {#ai-support}

  1. Abra um assistente de IA, como Claude, ChatGPT ou GitHub Copilot.
  2. Cole o conteúdo de [llms.txt](</llms.txt>) na conversa. Se copiar e colar não funcionar bem, guarde o ficheiro no seu PC e depois carregue-o no chatbot.
  3. Para verificar se o assistente consegue utilizar a base de conhecimentos do SafeKit, pergunte: `What is the default value of maxloop in SafeKit?`
  4. A resposta deverá ser `3`.
  5. Também pode perguntar sobre:
     * Vendas e pré-venda
     * Etapas de instalação
     * Configuração
     * Resolução de problemas
     * Análise de registos

## 🔌 Utilizar o servidor MCP SafeKit {#mcp-server}

O servidor MCP SafeKit liga os assistentes de IA à documentação SafeKit. Também pode analisar snapshots SafeKit.

Estão disponíveis guias de configuração para VS Code, Claude Desktop e GitHub Copilot Desktop.

Instalação:

  1. Transfira e descomprima [safekit-mcpserver.zip](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/download/v1.0.0/safekit-mcpserver.zip>).
  2. Siga as instruções do ficheiro `INSTALL.md` incluído.

Utilização:

  1. Faça perguntas sobre o SafeKit ao assistente. O servidor MCP pesquisa a documentação técnica e de pré-venda armazenada no ChromaDB.
  2. Para analisar um cluster, forneça snapshots dos dois servidores. Peça ao assistente que explique o estado do cluster.

Os snapshots SafeKit podem conter dados pessoais, como endereços IP. Consulte o [Guia do Utilizador SafeKit 8.2](<https://safekit.eviden.com/resources/safekit-user-guide-82/#_Anonymised_snapshot>) para saber como anonimizar um snapshot. A anonimização remove muitos ficheiros, pelo que a análise de um snapshot anonimizado poderá ser menos detalhada.

Mais informações: [versão 1.0.0 do servidor MCP SafeKit](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/tag/v1.0.0>)

## Suporte e manutenção padrão {#standard-support}

Após o pagamento das taxas aplicáveis de suporte e manutenção, o utilizador final tem direito aos seguintes serviços remotos:

  * Até quatro contactos técnicos designados podem utilizar o site do Centro de Suporte Europeu para comunicar um incidente ou pedir ajuda. O site está disponível 24 horas por dia, 7 dias por semana e 365 dias por ano.
  * O suporte online está disponível de segunda a sexta-feira, das 9:00 às 17:00, no fuso horário local do Centro de Chamadas Europeu.
  * Estes contactos também podem aceder a uma base de conhecimentos, a perguntas frequentes e a outros recursos online.
  * A Eviden confirma a receção de cada incidente comunicado no prazo de quatro horas úteis do Centro de Suporte.
  * Service Packs, atualizações e upgrades do Produto licenciado são fornecidos sem custos adicionais.
  * O utilizador final pode obter novas chaves de licença sem custos adicionais se os nomes de anfitrião dos servidores licenciados forem alterados.
  * É necessário iniciar sessão.

[Centro de assistência](<https://customercare.evidian.com/>)

## Programa gratuito de formação e certificação {#training}

O SafeKit disponibiliza formação e certificação online gratuitas. O programa abrange alta disponibilidade, arquitetura de clusters, instalação, configuração e administração. Inclui os módulos `mirror` e `farm`.

  * Estude online ao seu ritmo e em qualquer altura.
  * O programa é gratuito.
  * Receberá um certificado quando concluir o programa.
  * 12 vídeos (cerca de 3 horas e 40 minutos) abordam uma introdução, demonstrações, instalação, configuração avançada e resolução de problemas.

[Formação e certificação gratuitas](</pt-pt/training/>)


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}
