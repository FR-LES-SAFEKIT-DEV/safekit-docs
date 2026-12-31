---
title: "Redundância N-1: um backup para N servidores"
canonical: "https://safekit.eviden.com/pt-br/architectures/n-1-redundancy/"
description: "Redundância N-1 com SafeKit: N aplicações em N+1 servidores compartilham um único servidor de backup, com replicação em tempo real e failover automático, sem SAN."
category: "architectures"
lang: "pt-br"
topics: "Alta disponibilidade com replicação de dados e failover de aplicativos de N servidores para 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 52 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "Redundância N-1 com SafeKit: três servidores primários replicam suas aplicações para um único servidor de backup"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Redundância N-1: um backup para N servidores {#n-1-redundancy-one-backup-for-n-servers}

<div class="hero">

<div class="hero-copy">

Redundância N-1 com SafeKit: N aplicações em N+1 servidores compartilham um único servidor de backup, com replicação em tempo real e failover automático, sem SAN.

</div>

![Redundância N-1 com SafeKit: três servidores primários replicam suas aplicações para um único servidor de backup](/images/en/safekit-n-1-redundancy.webp)

</div>

## Alta disponibilidade com replicação de dados e failover de aplicativos de N servidores para 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### Redundância N-1 {#n-1-redundancy}


![Cluster de redundância N-1 com SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### Como funciona a redundância N-1? {#how-the-n-1-redundancy-works}

SafeKit oferece um cluster de redundância N-1 simples: N aplicativos são executados em N servidores primários, e um único servidor de backup assume o controle em caso de falha. Em um cluster de redundância N-1 SafeKit, cada aplicativo funciona em seus próprios diretórios replicados.

Ao contrário de um [cluster ativo-ativo](</pt-br/architectures/active-active-cluster-real-time-replication/>), quando um servidor primário falha, o servidor de backup não precisa lidar com uma carga de trabalho dupla.

Isso pressupõe que apenas um servidor primário falhe por vez no cluster de redundância N-1. A solução também pode lidar com várias falhas de servidor primário ao mesmo tempo. Nesse caso, o único servidor de backup executa a carga de trabalho combinada de todos os servidores com falha.

### Como implementar a redundância N-1? {#how-to-implement-n-1-redundancy}

Para configurar um cluster de redundância N-1 SafeKit, basta implantar N módulos mirror em N+1 servidores.

Observações:

  * Todos os aplicativos (Appli1, Appli2, Appli3) devem ser instalados no servidor de backup para o failover do aplicativo.
  * Cada módulo mirror tem seu próprio endereço IP virtual, seus próprios diretórios de arquivos replicados e seus próprios scripts de recuperação.



### Por que a redundância N-1 é especialmente adequada para máquinas virtuais e contêineres? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

A redundância N-1 é especialmente adequada para aplicações executadas em máquinas virtuais Hyper-V ou KVM, ou em contêineres Docker ou Podman. Após um failover, aplicações de diferentes servidores primários são executadas no mesmo servidor de backup. Isolada em sua própria máquina virtual ou em seu próprio contêiner, cada aplicação não pode interferir nas outras: nenhum conflito de portas, arquivos, bibliotecas, versões ou configurações do sistema.

Soluções SafeKit para esses ambientes:

  * [Alta disponibilidade do Hyper-V](</pt-br/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do KVM](</pt-br/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do Docker](</pt-br/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilidade do Podman](</pt-br/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}