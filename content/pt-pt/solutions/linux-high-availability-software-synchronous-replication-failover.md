---
title: "Linux: alta disponibilidade sem perda de dados"
canonical: "https://safekit.eviden.com/pt-pt/solutions/linux-high-availability-software-synchronous-replication-failover/"
description: "Alta disponibilidade Linux com SafeKit: cluster de dois nós com replicação síncrona e failover automático da sua aplicação, sem SAN."
category: "solutions"
lang: "pt-pt"
topics: "Alta disponibilidade SafeKit: principais vantagens, Como funciona o cluster mirror SafeKit para Linux?, Limitações da alta disponibilidade do SafeKit, Comparação: SafeKit vs. outras soluções de clustering, Guia em vídeo: configurar um cluster mirror SafeKit, Como implementa o SafeKit um cluster de alta disponibilidade para Linux sem SAN?, Alta disponibilidade nativa do Linux e SafeKit"
hashpart: "safekit-mirror-ha-overview, safekit-mirror-cluster, safekit-ha-limitations, safekit-mirror-ha-comparison, videoguide-safekit-mirror-cluster, safekit-mirror-ha-cluster, native-linux-high-availability-vs-safekit"
translation: "translate_md 2026-11-08.3 | glossaire 2026-11-08.11 | Translation LLM | 24 expressions"
image: "/images/en/safekit-high-availability-solutions-linux.jpg"
display_image: "/images/en/safekit-high-availability-solutions-linux.webp"
image_alt: "Alta disponibilidade Linux com SafeKit: dois servidores executam aplicações de linha de comandos com replicação em tempo real e utilizadores ligados através de um IP virtual"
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

Alta disponibilidade Linux com SafeKit: cluster de dois nós com replicação síncrona e failover automático da sua aplicação, sem SAN.

</div>

![Alta disponibilidade Linux com SafeKit: dois servidores executam aplicações de linha de comandos com replicação em tempo real e utilizadores ligados através de um IP virtual](/images/en/safekit-high-availability-solutions-linux.webp)

</div>


{{%  insert-safekit-solution-mirror-2-pt-pt app="Linux" guide="/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/" img="/images/pt-pt/safekit-linux-app-1024.svg"  %}}

## Alta disponibilidade nativa do Linux e SafeKit {#native-linux-high-availability-vs-safekit}

O Linux oferece opções nativas de alta disponibilidade. São a escolha certa em alguns casos, por exemplo para ter réplicas legíveis, mais de dois nós ou um failover muito rápido da base de dados. O **SafeKit** é mais simples quando pretende uma única solução de 2 nós que proteja a base de dados ou a aplicação juntamente com os seus ficheiros, com qualquer edição e sem armazenamento partilhado.

Solução | Failover automático | Infraestrutura mínima | Observações  
---|---|---|---  
Pacemaker + Corosync + DRBD | Sim | 2 servidores (dispositivo de quórum recomendado) | Várias ferramentas a configurar; fencing obrigatório  
SafeKit | Sim | 2 servidores | Faz o failover de toda a aplicação: os serviços da aplicação e as respetivas pastas de dados; todas as edições  

DRBD é uma marca registada da LINBIT.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}