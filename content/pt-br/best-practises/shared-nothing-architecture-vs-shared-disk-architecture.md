---
title: "Arquitetura sem compartilhamento vs. disco compartilhado"
canonical: "https://safekit.eviden.com/pt-br/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Clusters sem compartilhamento ou de disco compartilhado: SafeKit comparado ao clustering de failover do Windows, Pacemaker, Veritas InfoScale e NEC EXPRESSCLUSTER."
category: "best-practises"
lang: "pt-br"
topics: "Arquitetura sem compartilhamento versus arquitetura de disco compartilhado para clusters de alta disponibilidade, Arquitetura sem compartilhamento vs. arquitetura de disco compartilhado: prós e contras, Perguntas frequentes: cluster sem compartilhamento ou cluster de disco compartilhado"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "Arquitetura sem compartilhamento com discos locais replicados versus arquitetura de disco compartilhado com uma única matriz de discos"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "O SafeKit pode substituir um cluster de failover de disco compartilhado como o Windows Server Failover Clustering ou o Pacemaker?", "answer": "**Sim, para um aplicativo que é executado em dois servidores e cujos dados podem ser replicados.** O Windows Server Failover Clustering, o Pacemaker e o Veritas InfoScale geralmente dependem de um storage compartilhado (SAN), ou de um produto de replicação de disco separado, para os dados do aplicativo. O SafeKit replica em tempo real os diretórios do aplicativo entre os discos locais de dois servidores padrão e integra em um único produto o failover, o endereço IP virtual e o monitoramento do aplicativo, sem SAN e sem disco de quórum. Um cluster de disco compartilhado continua pertinente quando já existe uma SAN e uma equipe de TI gerencia bancos de dados muito grandes."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# Arquitetura sem compartilhamento vs. disco compartilhado {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

Arquitetura sem compartilhamento vs disco compartilhado em alta disponibilidade: o SafeKit replica dados entre servidores para evitar custos de SAN e simplificar o failover.

</div>

![Arquitetura sem compartilhamento com discos locais replicados versus arquitetura de disco compartilhado com uma única matriz de discos](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![Arquitetura SafeKit sem compartilhamento com armazenamento local replicado em comparação com um cluster de disco compartilhado](/images/pt-br/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## Arquitetura sem compartilhamento versus arquitetura de disco compartilhado para clusters de alta disponibilidade {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### Visão geral {#overview}

Este artigo compara duas arquiteturas para clusters de alta disponibilidade: a arquitetura sem compartilhamento e a arquitetura de disco compartilhado. Ele explica os prós e contras de cada uma. Aborda as restrições de hardware, o impacto na organização dos dados da aplicação, o tempo de recuperação e a simplicidade de implementação.


As tabelas comparativas abaixo detalham as diferenças entre uma arquitetura de disco compartilhado e SafeKit. Este produto de clustering de software implementa uma arquitetura sem compartilhamento.

### O que é uma arquitetura de disco compartilhado? {#what-is-a-shared-disk-architecture}

Uma arquitetura de disco compartilhado é baseada em dois servidores que compartilham um disco. Em caso de falha de hardware ou software, o aplicativo é reiniciado automaticamente no outro servidor. O clustering de failover Microsoft é um exemplo de uma arquitetura de disco compartilhado. Para obter detalhes, consulte [Requisitos de hardware de clustering de failover](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>).

Outros clusters de failover de disco compartilhado comuns são os clusters Pacemaker como o Red Hat Enterprise Linux High Availability e o SUSE Linux Enterprise High Availability, o Veritas InfoScale, o NEC EXPRESSCLUSTER X e o VMware vSphere HA com datastores compartilhados. Fabricantes de servidores como a Dell também documentam configurações de cluster PowerEdge que combinam seus servidores e storages compartilhados com o clustering de failover Microsoft. Para a alta disponibilidade de máquinas virtuais inteiras, consulte [HA de VM vs. HA de aplicativos](</pt-br/best-practises/vm-ha-vs-application-ha/>).

A maioria desses produtos também oferece uma opção de replicação de disco que dispensa o armazenamento compartilhado:

Produto | Configuração de disco compartilhado | Opção de replicação de disco
---|---|---
Windows Server Failover Clustering | SAN ou Cluster Shared Volumes | Storage Replica, Storage Spaces Direct ou SIOS DataKeeper Cluster Edition
Pacemaker | Volumes LVM compartilhados ou GFS2 | DRBD
Veritas InfoScale | Grupos de discos compartilhados | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | Recursos de disco em um disco compartilhado | Recursos de disco espelhado, ou recursos de disco híbrido que espelham um disco compartilhado em outro site

Essas opções replicam os dados em nível de bloco. As diferenças em relação à replicação de arquivos em nível de byte do SafeKit são explicadas em [Replicação de arquivos em nível de byte vs. replicação de disco em nível de bloco](</pt-br/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

Essa arquitetura geralmente tem restrições de hardware: armazenamento compartilhado externo específico, placas específicas dentro dos servidores e switches específicos entre os servidores e o armazenamento compartilhado.

Uma arquitetura de disco compartilhado tem um forte impacto na organização dos dados do aplicativo. Todos os dados do aplicativo devem estar localizados no disco compartilhado, para que o aplicativo possa ser reiniciado após um failover.

Além disso, em caso de failover, um procedimento de recuperação do sistema de arquivos geralmente é executado no disco compartilhado. Isso aumenta o tempo objetivo de recuperação (RTO).

Por fim, a solução não é fácil de configurar. São necessárias habilidades de hardware para configurar o hardware específico. Também são necessárias habilidades de aplicativo para colocar os dados do aplicativo no disco compartilhado.

### O que é uma arquitetura sem compartilhamento? {#what-is-a-shared-nothing-architecture-}

Uma arquitetura sem compartilhamento é baseada em dois servidores que replicam dados em tempo real. Em caso de falha de hardware ou software, o aplicativo reinicia automaticamente no outro servidor. SafeKit é um exemplo de uma arquitetura sem compartilhamento.

Existem dois tipos de replicação de dados: replicação de arquivos em nível de byte e replicação de disco em nível de bloco. Para obter detalhes, consulte [Replicação de arquivos em nível de byte vs. replicação de disco em nível de bloco](</pt-br/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>). Este artigo considera a replicação de arquivos em nível de byte, porque ela tem muitas vantagens sobre a replicação de disco em nível de bloco.

A arquitetura sem compartilhamento não tem restrições de hardware. Os servidores podem ser físicos ou virtuais, com qualquer tipo de organização de disco. A replicação de arquivos em tempo real é executada na rede padrão entre os servidores. [A replicação síncrona](</pt-br/best-practises/synchronous-replication-vs-asynchronous-replication/>) garante zero perda de dados.

Essa arquitetura não tem impacto na organização dos dados do aplicativo. Por exemplo, a replicação de arquivos em tempo real funciona mesmo que os dados do aplicativo estejam no disco do sistema.

No caso de um failover, o objetivo de tempo de recuperação (RTO) é reduzido para o tempo de reinicialização do aplicativo. O aplicativo é reiniciado nos arquivos replicados do servidor secundário.

Por fim, a solução é muito simples de configurar. Você só precisa configurar os caminhos dos diretórios a serem replicados.

## Arquitetura sem compartilhamento vs. arquitetura de disco compartilhado: prós e contras {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-pt-br  %}}

## Perguntas frequentes: cluster sem compartilhamento ou cluster de disco compartilhado {#faq-shared-nothing-vs-shared-disk-cluster}

### O SafeKit pode substituir um cluster de failover de disco compartilhado como o Windows Server Failover Clustering ou o Pacemaker? {#can-safekit-replace-a-shared-disk-failover-cluster}

**Sim, para um aplicativo que é executado em dois servidores e cujos dados podem ser replicados.** O Windows Server Failover Clustering, o Pacemaker e o Veritas InfoScale geralmente dependem de um storage compartilhado (SAN), ou de um produto de replicação de disco separado, para os dados do aplicativo. O SafeKit replica em tempo real os diretórios do aplicativo entre os discos locais de dois servidores padrão e integra em um único produto o failover, o endereço IP virtual e o monitoramento do aplicativo, sem SAN e sem disco de quórum. Um cluster de disco compartilhado continua pertinente quando já existe uma SAN e uma equipe de TI gerencia bancos de dados muito grandes.

Microsoft e Windows Server são marcas comerciais da Microsoft Corporation. Red Hat é uma marca comercial da Red Hat, Inc. SUSE é uma marca comercial da SUSE LLC. Veritas e InfoScale são marcas comerciais de seus respectivos proprietários. VMware e vSphere são marcas comerciais da Broadcom Inc. DRBD é uma marca comercial da LINBIT. EXPRESSCLUSTER é uma marca comercial da NEC Corporation. Dell e PowerEdge são marcas comerciais da Dell Inc. SIOS DataKeeper é uma marca comercial da SIOS Technology Corp.


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}