---
title: "Software de continuidade e recuperação de desastres"
canonical: "https://safekit.eviden.com/pt-pt/use-cases/business-continuity-and-disaster-recovery-software/"
description: "Continuidade de negócio e recuperação de desastres com SafeKit: um cluster de dois nós em duas salas de servidores, com replicação síncrona e failover automático."
category: "use-cases"
lang: "pt-pt"
topics: "Software de continuidade de negócios e recuperação de desastres"
hashpart: "business-continuity-and-disaster-recovery-software"
translation: "translate_md 2026-11-16.4 | glossaire 2026-11-16.12 | Translation LLM | 50 expressions"
image: "/images/en/safekit-business-continuity-disaster-recovery.jpg"
display_image: "/images/en/safekit-business-continuity-disaster-recovery.webp"
image_alt: "Continuidade de negócio e recuperação após desastre com SafeKit: failover automático entre duas salas de servidores com replicação em tempo real"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "Article"
---

# Software de continuidade e recuperação de desastres {#business-continuity-disaster-recovery-2-node-clusters}

<div class="hero">

<div class="hero-copy">

Continuidade de negócio e recuperação de desastres com SafeKit: um cluster de dois nós em duas salas de servidores, com replicação síncrona e failover automático.

</div>

![Continuidade de negócio e recuperação após desastre com SafeKit: failover automático entre duas salas de servidores com replicação em tempo real](/images/en/safekit-business-continuity-disaster-recovery.webp)

</div>

## Software de continuidade de negócios e recuperação de desastres {#business-continuity-and-disaster-recovery-software}

### Razões para escolher o software SafeKit para a continuidade do negócio e recuperação de desastres {#reasons-to-choose-the-safekit-software-for-business-continuity-and-disaster-recovery}


![Software simples de continuidade de negócios e recuperação de desastres com SafeKit](/images/en/remote-datacenters.png "w:300")


A configuração é a mesma, quer implemente um cluster SafeKit numa sala de servidores ou em duas salas de servidores remotas. O único requisito é uma LAN estendida ou uma VLAN estendida entre os locais remotos.

### Como implementar uma solução simples de alta disponibilidade entre duas salas de servidores remotas? {#how-to-implement-a-simple-high-availability-solution-between-two-remote-computer-rooms}

Com SafeKit, pode facilmente implementar o módulo mirror e o módulo <span class="notranslate farm-term" translate="no">farm</span> em servidores localizados em salas de servidores remotas. Não é necessária nenhuma configuração especial de cluster. SafeKit combina, portanto, a continuidade de negócios e a recuperação de desastres numa única e simples arquitetura. SafeKit também lida com o isolamento de rede sem um terceiro servidor ou um disco de quórum especial. Leia mais sobre [a gestão de split brain](</pt-pt/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>).

### Continuidade de negócios vs. soluções de cópia de segurança {#business-continuity-vs-backup-solutions}

As soluções de continuidade de negócio e de cópia de segurança abordam diferentes cenários de falha. São complementares, não intercambiáveis. O clustering de alta disponibilidade SafeKit garante a continuidade do negócio. Mantém as aplicações a funcionar com interrupções mínimas quando um servidor ou uma aplicação falha, graças à replicação em tempo real e ao failover automático. As soluções de cópia de segurança protegem contra perdas mais amplas, como ataques de ransomware ou erros do operador. Geralmente, baseiam-se em cópias de dados externas que são restauradas posteriormente. A recuperação demora mais tempo e não existe failover automático.

Saiba mais sobre [como combinar a alta disponibilidade SafeKit com as cópias de segurança para recuperação de desastres](</pt-pt/best-practises/high-availability-disaster-recovery-hadr/>).


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}