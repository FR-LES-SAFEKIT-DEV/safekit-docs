---
title: "Suporte do SafeKit e assistente de IA"
canonical: "https://safekit.eviden.com/pt-br/resources/safekit-support/"
description: "Obtenha ajuda SafeKit com um assistente de IA ou com o servidor SafeKit MCP. Saiba mais sobre suporte, relatórios de incidentes, treinamento e certificação."
category: "resources"
lang: "pt-br"
topics: "Use o SafeKit com um assistente de IA, Use o servidor MCP SafeKit, Suporte e manutenção padrão, Programa gratuito de treinamento e certificação"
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

# Suporte do SafeKit e assistente de IA {#safekit-support-and-ai-assistant}

<div class="hero">

<div class="hero-copy">

Obtenha ajuda para o SafeKit por meio de um assistente de IA ou do servidor MCP SafeKit. Saiba mais sobre suporte, registro de incidentes, treinamento online gratuito e certificação.

</div>

![Suporte SafeKit assistido por IA: um assistente de IA analisa um snapshot do cluster, além do suporte e da manutenção padrão](/images/en/safekit-support.webp)

</div>

## 🤖 Use o SafeKit com um assistente de IA {#ai-support}

  1. Abra um assistente de IA, como Claude, ChatGPT ou GitHub Copilot.
  2. Cole o conteúdo de [llms.txt](</llms.txt>) no chat. Se copiar e colar não funcionar bem, salve o arquivo no seu PC e depois envie-o para o chatbot.
  3. Para verificar se o assistente consegue usar a base de conhecimento do SafeKit, pergunte: `What is the default value of maxloop in SafeKit?`
  4. A resposta deve ser `3`.
  5. Você também pode perguntar sobre:
     * Vendas e pré-vendas
     * Etapas de instalação
     * Configuração
     * Solução de problemas
     * Análise de logs

## 🔌 Use o servidor MCP SafeKit {#mcp-server}

O servidor MCP SafeKit conecta assistentes de IA à documentação do SafeKit. Ele também pode analisar snapshots do SafeKit.

Há guias de configuração para VS Code, Claude Desktop e GitHub Copilot Desktop.

Instalação:

  1. Baixe e descompacte [safekit-mcpserver.zip](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/download/v1.0.0/safekit-mcpserver.zip>).
  2. Siga as instruções no arquivo `INSTALL.md` incluído.

Uso:

  1. Faça perguntas sobre o SafeKit ao assistente. O servidor MCP pesquisa a documentação técnica e de pré-vendas armazenada no ChromaDB.
  2. Para revisar um cluster, forneça snapshots dos dois servidores. Peça ao assistente que explique o status do cluster.

Os snapshots do SafeKit podem conter dados pessoais, como endereços IP. Consulte o [Guia do Usuário do SafeKit 8.2](<https://safekit.eviden.com/resources/safekit-user-guide-82/#_Anonymised_snapshot>) para saber como anonimizar um snapshot. A anonimização remove muitos arquivos, portanto a análise de um snapshot anonimizado pode ser menos detalhada.

Mais informações: [versão 1.0.0 do servidor MCP SafeKit](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/tag/v1.0.0>)

## Suporte e manutenção padrão {#standard-support}

Após o pagamento das taxas aplicáveis de suporte e manutenção, o usuário final tem direito aos seguintes serviços remotos:

  * Até quatro contatos técnicos designados podem usar o site do Centro de Suporte Europeu para registrar um incidente ou solicitar ajuda. O site fica disponível 24 horas por dia, 7 dias por semana e 365 dias por ano.
  * O suporte online está disponível de segunda a sexta-feira, das 9h às 17h, no fuso horário local do Call Center Europeu.
  * Esses contatos também podem acessar uma base de conhecimento, perguntas frequentes e outros recursos online.
  * A Eviden confirma o recebimento de cada incidente registrado em até quatro horas úteis do Centro de Suporte.
  * Service Packs, atualizações e upgrades do Produto licenciado são fornecidos sem custo adicional.
  * O usuário final pode obter novas chaves de licença sem custo adicional se os nomes de host dos servidores licenciados mudarem.
  * É necessário fazer login.

[Central de atendimento](<https://customercare.evidian.com/>)

## Programa gratuito de treinamento e certificação {#training}

O SafeKit oferece treinamento e certificação online gratuitos. O programa aborda alta disponibilidade, arquitetura de cluster, instalação, configuração e administração. Inclui os módulos `mirror` e `farm`.

  * Estude online no seu ritmo e a qualquer momento.
  * O programa é gratuito.
  * Você recebe um certificado ao concluir o programa.
  * 12 vídeos (cerca de 3 horas e 40 minutos) abrangem uma introdução, demonstrações, instalação, configuração avançada e solução de problemas.

[Treinamento e certificação gratuitos](</pt-br/training/>)


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}
