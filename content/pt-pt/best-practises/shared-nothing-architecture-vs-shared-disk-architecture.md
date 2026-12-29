---
title: "Arquitetura sem partilha vs. disco partilhado"
canonical: "https://safekit.eviden.com/pt-pt/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "Clusters sem partilha ou de disco partilhado: SafeKit comparado com o clustering de failover do Windows, Pacemaker, Veritas InfoScale e NEC EXPRESSCLUSTER."
category: "best-practises"
lang: "pt-pt"
topics: "Arquitetura sem partilha vs. arquitetura de disco partilhado para clusters de alta disponibilidade, Arquitetura sem partilha vs. arquitetura de disco partilhado: Prós e Contras, Perguntas frequentes: cluster sem partilha ou cluster de disco partilhado"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "Arquitetura sem partilha com discos locais replicados versus arquitetura de disco partilhado com uma única matriz de discos"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "O SafeKit pode substituir um cluster de failover de disco partilhado como o Windows Server Failover Clustering ou o Pacemaker?", "answer": "**Sim, para uma aplicação que é executada em dois servidores e cujos dados podem ser replicados.** O Windows Server Failover Clustering, o Pacemaker e o Veritas InfoScale recorrem geralmente a um storage partilhado (SAN), ou a um produto de replicação de disco separado, para os dados da aplicação. O SafeKit replica em tempo real os diretórios da aplicação entre os discos locais de dois servidores padrão e integra num único produto o failover, o endereço IP virtual e a monitorização da aplicação, sem SAN e sem disco de quórum. Um cluster de disco partilhado continua pertinente quando já existe uma SAN e uma equipa de TI gere bases de dados muito grandes."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# Arquitetura sem partilha vs. disco partilhado {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

Arquitetura sem partilha vs disco partilhado para alta disponibilidade: como o SafeKit replica dados entre servidores para evitar custos de SAN e simplificar o failover.

</div>

![Arquitetura sem partilha com discos locais replicados versus arquitetura de disco partilhado com uma única matriz de discos](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![Arquitetura SafeKit sem partilha com armazenamento local replicado em comparação com um cluster de disco partilhado](/images/pt-pt/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## Arquitetura sem partilha vs. arquitetura de disco partilhado para clusters de alta disponibilidade {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### Visão Geral {#overview}

Este artigo compara duas arquiteturas para clusters de alta disponibilidade: a arquitetura sem partilha e a arquitetura de disco partilhado. Explica os seus prós e contras. Aborda as restrições de hardware, o impacto na organização dos dados da aplicação, o tempo de recuperação e a simplicidade de implementação.


As tabelas de comparação abaixo detalham as diferenças entre uma arquitetura de disco partilhado e SafeKit. Este produto de clustering de software implementa uma arquitetura sem partilha.

### O que é uma arquitetura de disco partilhado? {#what-is-a-shared-disk-architecture}

Uma arquitetura de disco partilhado baseia-se em dois servidores que partilham um disco. Em caso de falha de hardware ou software, a aplicação reinicia automaticamente no outro servidor. O clustering de failover Microsoft é um exemplo de uma arquitetura de disco partilhado. Para obter mais detalhes, consulte [Requisitos de hardware para clustering de failover](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>).

Outros clusters de failover de disco partilhado comuns são os clusters Pacemaker como o Red Hat Enterprise Linux High Availability e o SUSE Linux Enterprise High Availability, o Veritas InfoScale, o NEC EXPRESSCLUSTER X e o VMware vSphere HA com datastores partilhados. Fabricantes de servidores como a Dell também documentam configurações de cluster PowerEdge que combinam os seus servidores e storages partilhados com o clustering de failover Microsoft. Para a alta disponibilidade de máquinas virtuais inteiras, consulte [HA de VM vs. HA de aplicações](</pt-pt/best-practises/vm-ha-vs-application-ha/>).

A maioria destes produtos também oferece uma opção de replicação de disco que dispensa o armazenamento partilhado:

Produto | Configuração de disco partilhado | Opção de replicação de disco
---|---|---
Windows Server Failover Clustering | SAN ou Cluster Shared Volumes | Storage Replica, Storage Spaces Direct ou SIOS DataKeeper Cluster Edition
Pacemaker | Volumes LVM partilhados ou GFS2 | DRBD
Veritas InfoScale | Grupos de discos partilhados | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | Recursos de disco num disco partilhado | Recursos de disco espelhado, ou recursos de disco híbrido que espelham um disco partilhado noutro local

Estas opções replicam os dados ao nível de bloco. As diferenças em relação à replicação de ficheiros ao nível de byte do SafeKit são explicadas em [Replicação de ficheiros ao nível de byte vs. replicação de disco ao nível de bloco](</pt-pt/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>).

Esta arquitetura tem geralmente restrições de hardware: armazenamento partilhado externo específico, placas específicas dentro dos servidores e comutadores específicos entre os servidores e o armazenamento partilhado.

Uma arquitetura de disco partilhado tem um forte impacto na organização dos dados da aplicação. Todos os dados da aplicação devem estar localizados no disco partilhado, para que a aplicação possa ser reiniciada após um failover.

Além disso, em caso de failover, um procedimento de recuperação do sistema de ficheiros é geralmente executado no disco partilhado. Isto aumenta o tempo objetivo de recuperação (RTO).

Finalmente, a solução não é fácil de configurar. São necessárias competências de hardware para configurar o hardware específico. São também necessárias competências de aplicação para colocar os dados da aplicação no disco partilhado.

### O que é uma arquitetura sem partilha? {#what-is-a-shared-nothing-architecture-}

Uma arquitetura sem partilha baseia-se em dois servidores que replicam dados em tempo real. Em caso de falha de hardware ou software, a aplicação reinicia automaticamente no outro servidor. SafeKit é um exemplo de uma arquitetura sem partilha.

Existem dois tipos de replicação de dados: replicação de ficheiros ao nível de byte e replicação de disco ao nível de bloco. Para mais detalhes, consulte [Replicação de ficheiros ao nível de byte vs. replicação de disco ao nível de bloco](</pt-pt/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>). Este artigo considera a replicação de ficheiros ao nível de byte, porque tem muitas vantagens sobre a replicação de disco ao nível de bloco.

A arquitetura sem partilha não tem restrições de hardware. Os servidores podem ser físicos ou virtuais, com qualquer tipo de organização de disco. A replicação de ficheiros em tempo real é executada através da rede padrão entre os servidores. [A replicação síncrona](</pt-pt/best-practises/synchronous-replication-vs-asynchronous-replication/>) garante a perda zero de dados.

Esta arquitetura não tem qualquer impacto na organização dos dados da aplicação. Por exemplo, a replicação de ficheiros em tempo real funciona mesmo que os dados da aplicação estejam no disco do sistema.

Em caso de failover, o objetivo de tempo de recuperação (RTO) é reduzido ao tempo de reinício da aplicação. A aplicação reinicia nos ficheiros replicados do servidor secundário.

Finalmente, a solução é muito simples de configurar. Basta configurar os caminhos dos diretórios a replicar.

## Arquitetura sem partilha vs. arquitetura de disco partilhado: Prós e Contras {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-pt-pt  %}}

## Perguntas frequentes: cluster sem partilha ou cluster de disco partilhado {#faq-shared-nothing-vs-shared-disk-cluster}

### O SafeKit pode substituir um cluster de failover de disco partilhado como o Windows Server Failover Clustering ou o Pacemaker? {#can-safekit-replace-a-shared-disk-failover-cluster}

**Sim, para uma aplicação que é executada em dois servidores e cujos dados podem ser replicados.** O Windows Server Failover Clustering, o Pacemaker e o Veritas InfoScale recorrem geralmente a um storage partilhado (SAN), ou a um produto de replicação de disco separado, para os dados da aplicação. O SafeKit replica em tempo real os diretórios da aplicação entre os discos locais de dois servidores padrão e integra num único produto o failover, o endereço IP virtual e a monitorização da aplicação, sem SAN e sem disco de quórum. Um cluster de disco partilhado continua pertinente quando já existe uma SAN e uma equipa de TI gere bases de dados muito grandes.

Microsoft e Windows Server são marcas comerciais da Microsoft Corporation. Red Hat é uma marca comercial da Red Hat, Inc. SUSE é uma marca comercial da SUSE LLC. Veritas e InfoScale são marcas comerciais dos respetivos proprietários. VMware e vSphere são marcas comerciais da Broadcom Inc. DRBD é uma marca comercial da LINBIT. EXPRESSCLUSTER é uma marca comercial da NEC Corporation. Dell e PowerEdge são marcas comerciais da Dell Inc. SIOS DataKeeper é uma marca comercial da SIOS Technology Corp.


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}