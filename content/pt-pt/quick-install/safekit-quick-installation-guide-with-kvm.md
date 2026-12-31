---
title: "Instalar SafeKit: alta disponibilidade de KVM (kvm.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-with-kvm/"
description: "Guia passo a passo: instale o módulo SafeKit kvm.safe para alta disponibilidade ao nível da VM, com replicação e failover de máquinas virtuais KVM em Linux."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para KVM, Limitações da alta disponibilidade do SafeKit, Visão geral da solução SafeKit/KVM, Instalação da solução SafeKit/KVM no Linux (kvm.safe), Configuração passo a passo da solução SafeKit/KVM, Demonstração de uma solução de alta disponibilidade ao nível da máquina virtual"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--kvm-solution, installation-of-the-safekit--kvm-solution-on-linux-kvmsafe, step-by-step-configuration-of-the-safekit--kvm-solution, demonstration-of-a-vm-level-high-availability-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Instalar SafeKit: alta disponibilidade de KVM (kvm.safe) {#install-safekit-for-kvm-high-availability-kvmsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit kvm.safe para alta disponibilidade ao nível da VM, com replicação e failover de máquinas virtuais KVM em Linux.

</div>

![Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Instalar SafeKit: alta disponibilidade de KVM (kvm.safe)](/images/pt-pt/safekit-kvm-repli-720-720-install.svg "w:512")

Para executar várias máquinas virtuais num cluster ativo-ativo, implemente o módulo **kvm.safe** várias vezes com nomes diferentes, um módulo para cada máquina virtual. Aplique este guia de instalação uma vez para cada módulo, com o nome da máquina virtual. Em seguida, pode escolher o servidor primário de cada módulo para repartir a carga entre os dois servidores.

![Cluster KVM ativo-ativo SafeKit: a VM 1 é primária no servidor 1 e a VM 2 no servidor 2, cada uma replicada em tempo real no outro servidor](/images/pt-pt/safekit-kvm-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-pt app="KVM" mod="kvm"  %}}
 

## Visão geral da solução SafeKit/KVM {#overview-of-the-safekit--kvm-solution}

A solução é descrita aqui: **💡 [Alta Disponibilidade Simples Linux KVM sem Armazenamento Partilhado](</pt-pt/solutions/linux-kvm-high-availability-replication-automatic-failover-load-balancing/>)**

## Instalação da solução SafeKit/KVM no Linux (kvm.safe) {#installation-of-the-safekit--kvm-solution-on-linux-kvmsafe}

### Pré-requisitos {#prerequisites}

  * KVM instalado em 2 nós Linux.
  * Aplicações críticas instaladas dentro de uma ou mais máquinas virtuais.
  * Máximo de 32 máquinas virtuais por anfitrião KVM.
  * O total de dados replicados é limitado a alguns terabytes — para além disso, o tempo de resincronização torna-se significativo.
  * Interconexão mínima de 1 Gb/s entre nós (10 Gb/s recomendado para resincronização mais rápida).
  * A redundância de IP requer que ambos os nós estejam na mesma LAN ou LAN estendida (L2) — redes L3 com encaminhamento não são suportadas (exceto com [balanceadores de carga em nuvem](</pt-pt/resources/safekit-user-guide-82/#Cloud>) 🛠️).



{{%  insert-safekit-installation-package-linux-pt-pt app="KVM" mod="kvm"  %}}

{{%  insert-safekit-82-installation-module-linux-pt-pt app="KVM" mod="kvm"  %}}
 

## Configuração passo a passo da solução SafeKit/KVM {#step-by-step-configuration-of-the-safekit--kvm-solution}


{{%  insert-safekit-82-kvm-configuration-pt-pt app="KVM" mod="kvm"  %}}
 

## Demonstração de uma solução de alta disponibilidade ao nível da máquina virtual {#demonstration-of-a-vm-level-high-availability-solution}


{{%  insert-safekit-hyperv-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}