---
title: "Cluster com balanceamento de carga e espelhamento"
canonical: "https://safekit.eviden.com/pt-br/architectures/clustering-software-load-balancing-mirroring/"
description: "Combine módulos farm e mirror do SafeKit: o balanceamento de carga escala o front-end e a replicação síncrona protege os dados do back-end, no Windows e Linux."
category: "architectures"
lang: "pt-br"
topics: "Alta disponibilidade e escalabilidade de aplicações web e de banco de dados críticas com o software de cluster SafeKit"
hashpart: "high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software"
translation: "translate_md 2026-11-21.2 | glossaire 2026-11-21.11 | Translation LLM | 52 expressions"
image: "/images/en/safekit-clustering-software-load-balancing-mirroring.jpg"
display_image: "/images/en/safekit-clustering-software-load-balancing-mirroring.webp"
image_alt: "Arquitetura SafeKit em várias camadas: cluster farm web com balanceamento de carga por software nos servidores, conectado a um cluster mirror de banco de dados que replica discos locais em tempo real"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Cluster com balanceamento de carga e espelhamento {#cluster-with-load-balancing-and-mirroring}

<div class="hero">

<div class="hero-copy">

Combine módulos farm e mirror do SafeKit: o balanceamento de carga escala o front-end e a replicação síncrona protege os dados do back-end, no Windows e Linux.

</div>

![Arquitetura SafeKit em várias camadas: cluster farm web com balanceamento de carga por software nos servidores, conectado a um cluster mirror de banco de dados que replica discos locais em tempo real](/images/en/safekit-clustering-software-load-balancing-mirroring.webp)

</div>

## Alta disponibilidade e escalabilidade de aplicações web e de banco de dados críticas com o software de cluster SafeKit {#high-availability-and-scalability-of-critical-web-and-database-applications-with-the-safekit-clustering-software}

### Balanceamento de carga, espelhamento e failover {#load-balancing-mirroring-and-failover}


![Clustering SafeKit com balanceamento de carga e espelhamento](/images/en/safekit-farm-mirror-300-4.png "w:300")


### Exemplo com o software de cluster SafeKit {#example-with-the-safekit-clustering-software}

Por exemplo, com o software de cluster SafeKit, você pode implementar o balanceamento de carga para IIS e o espelhamento para o Microsoft SQL Server.

Para fazer isso, implante um módulo <span class="notranslate farm-term" translate="no">farm</span> para IIS e um módulo mirror para Microsoft SQL Server. Cada módulo é configurado com seu próprio endereço IP virtual e seus próprios scripts de reinicialização.

Os dois módulos podem ser implantados em um único cluster de dois servidores, onde IIS e Microsoft SQL Server são executados. Alternativamente, os dois módulos podem ser implantados em dois clusters separados com servidores diferentes.

Com o software de cluster SafeKit, a implantação nos mesmos servidores ou em servidores diferentes funciona exatamente da mesma maneira.

### Solução de alta disponibilidade e escalabilidade {#high-availability-and-scalability-solution}

O software de cluster SafeKit oferece uma solução simples de alta disponibilidade e escalabilidade para aplicações web e de banco de dados críticas.

O balanceamento de carga da rede, o espelhamento de dados em tempo real e failover de aplicativos são gerenciados de forma consistente em um único produto.

Ao contrário do clustering de hardware, o software de cluster SafeKit não requer discos compartilhados, SANs replicadas, balanceadores de carga de hardware ou edições Enterprise de sistemas operacionais ou bancos de dados.


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}