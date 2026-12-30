---
title: "Linux: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-br/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Alta disponibilidade do Linux com SafeKit: cluster de dois nós com replicação síncrona e failover automático da sua aplicação, sem SAN."
category: "solutions"
lang: "pt-br"
topics: "Alta disponibilidade SafeKit: principais vantagens, Como funciona o cluster mirror SafeKit para Linux?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit vs. outras soluções de clustering, Guia em vídeo: configurar um cluster mirror SafeKit, Como o SafeKit implementa um cluster de alta disponibilidade para Linux sem SAN?, Alta disponibilidade nativa do Linux e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-linux-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilidade Linux com SafeKit: dois servidores executam aplicativos de linha de comando com replicação em tempo real e usuários conectados por um IP virtual"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaMentions: [{"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Corosync", "maker": "ClusterLabs"}, {"name": "DRBD", "maker": "LINBIT"}]
---

# Linux: alta disponibilidade sem perda de dados {#linux-high-availability-with-zero-data-loss}

<div class="hero">

<div class="hero-copy">

Alta disponibilidade do Linux com SafeKit: cluster de dois nós com replicação síncrona e failover automático da sua aplicação, sem SAN.

</div>

![Alta disponibilidade Linux com SafeKit: dois servidores executam aplicativos de linha de comando com replicação em tempo real e usuários conectados por um IP virtual](/images/en/safekit-high-availability-solutions-linux.webp)

</div>


{{%  insert-safekit-solution-mirror-2-pt-br app="Linux" guide="/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/" img="/images/pt-br/safekit-linux-app-1024.svg"  %}}

## Alta disponibilidade nativa do Linux e SafeKit {#native-linux-high-availability-vs-safekit}

O Linux oferece opções nativas de alta disponibilidade. Elas são a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido do banco de dados. O **SafeKit** é mais simples quando você quer uma única solução de 2 nós que proteja o banco de dados ou a aplicação junto com seus arquivos, com qualquer edição e sem armazenamento compartilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Pacemaker + Corosync + DRBD | Sim | 2 servidores (dispositivo de quórum recomendado) | Várias ferramentas para configurar; fencing obrigatório  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: os serviços da aplicação e suas pastas de dados; todas as edições  

DRBD é uma marca registrada da LINBIT.

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}