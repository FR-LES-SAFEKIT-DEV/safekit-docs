---
title: "Redundância N-1: um backup para N servidores"
canonical: "https://safekit.eviden.com/pt-pt/architectures/n-1-redundancy/"
description: "Redundância N-1 com SafeKit: N aplicações em N+1 servidores partilham um único servidor de backup, com replicação em tempo real e failover automático, sem SAN."
category: "architectures"
lang: "pt-pt"
topics: "Alta disponibilidade com replicação de dados e failover de aplicações de N servidores para 1"
hashpart: "high-availability-with-data-replication-and-application-failover-from-n-servers-to-1"
translation: "translate_md 2026-11-22.1 | glossaire 2026-11-22.2 | Translation LLM | 52 expressions"
image: "/images/en/safekit-n-1-redundancy.jpg"
display_image: "/images/en/safekit-n-1-redundancy.webp"
image_alt: "Redundância N-1 com SafeKit: três servidores primários replicam as suas aplicações para um único servidor de reserva"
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

Redundância N-1 com SafeKit: N aplicações em N+1 servidores partilham um único servidor de backup, com replicação em tempo real e failover automático, sem SAN.

</div>

![Redundância N-1 com SafeKit: três servidores primários replicam as suas aplicações para um único servidor de reserva](/images/en/safekit-n-1-redundancy.webp)

</div>

## Alta disponibilidade com replicação de dados e failover de aplicações de N servidores para 1 {#high-availability-with-data-replication-and-application-failover-from-n-servers-to-1}

### Redundância N-1 {#n-1-redundancy}


![Cluster de redundância N-1 com SafeKit](/images/en/safekit-n-1-300-3.png "w:300")


### Como funciona a redundância N-1? {#how-the-n-1-redundancy-works}

SafeKit oferece um cluster de redundância N-1 simples: N aplicações são executadas em N servidores primários, e um único servidor de backup assume o controlo em caso de falha. Num cluster de redundância N-1 SafeKit, cada aplicação trabalha nos seus próprios diretórios replicados.

Ao contrário de um [cluster ativo-ativo](</pt-pt/architectures/active-active-cluster-real-time-replication/>), quando um servidor primário falha, o servidor de backup não tem de lidar com uma carga de trabalho dupla.

Isto pressupõe que apenas um servidor primário falha de cada vez no cluster de redundância N-1. A solução também pode lidar com várias falhas de servidores primários ao mesmo tempo. Neste caso, o único servidor de backup executa a carga de trabalho combinada de todos os servidores que falharam.

### Como Implementar a Redundância N-1? {#how-to-implement-n-1-redundancy}

Para configurar um cluster de redundância N-1 SafeKit, basta implementar N módulos mirror em N+1 servidores.

Notas:

  * Todas as aplicações (Appli1, Appli2, Appli3) devem ser instaladas no servidor de backup para o failover da aplicação.
  * Cada módulo mirror tem o seu próprio endereço IP virtual, os seus próprios diretórios de ficheiros replicados e os seus próprios scripts de recuperação.



### Porque é que a redundância N-1 é particularmente adequada para máquinas virtuais e contentores? {#why-n-1-redundancy-suits-virtual-machines-and-containers}

A redundância N-1 é particularmente adequada para aplicações executadas em máquinas virtuais Hyper-V ou KVM, ou em contentores Docker ou Podman. Após um failover, aplicações de diferentes servidores primários são executadas no mesmo servidor de reserva. Isolada na sua própria máquina virtual ou no seu próprio contentor, cada aplicação não pode interferir com as outras: nenhum conflito de portas, ficheiros, bibliotecas, versões ou definições do sistema.

Soluções SafeKit para estes ambientes:

  * [Alta disponibilidade do Hyper-V](</pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do KVM](</pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)
  * [Alta disponibilidade do Docker](</pt-pt/solutions/docker-container-high-availability-cluster-synchronous-replication-failover/>)
  * [Alta disponibilidade do Podman](</pt-pt/solutions/podman-the-simplest-high-availability-cluster-between-two-redundant-servers/>)


{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}