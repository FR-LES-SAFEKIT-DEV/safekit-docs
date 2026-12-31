---
title: "Instalar SafeKit: alta disponibilidade de Hyper-V (hyperv.safe)"
canonical: "https://safekit.eviden.com/pt-pt/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Guia passo a passo: instale o módulo SafeKit hyperv.safe para alta disponibilidade ao nível da máquina virtual, com replicação e failover de máquinas virtuais Hyper-V."
category: "quick-install"
lang: "pt-pt"
topics: "Guia de Instalação Rápida de Alta Disponibilidade para Hyper-V, Limitações da alta disponibilidade do SafeKit, Visão geral da solução SafeKit/Hyper-V, Instalação da solução SafeKit/Hyper-V no Windows (hyperv.safe), Configuração passo a passo da solução SafeKit/Hyper-V, Demonstração da solução SafeKit/Hyper-V"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 30 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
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

# Instalar SafeKit: alta disponibilidade de Hyper-V (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Guia passo a passo: instale o módulo SafeKit hyperv.safe para alta disponibilidade ao nível da VM, com replicação e failover de VMs Hyper-V entre dois servidores.

</div>

![Alta disponibilidade de máquinas virtuais com SafeKit: máquinas virtuais replicadas entre dois anfitriões de hipervisor e reiniciadas no segundo após uma falha](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Instalar SafeKit: alta disponibilidade de Hyper-V (hyperv.safe)](/images/pt-pt/safekit-vm-repli-720-720-install.svg "w:512")

Para executar várias máquinas virtuais num cluster ativo-ativo, implemente o módulo **hyperv.safe** várias vezes com nomes diferentes, um módulo para cada máquina virtual. Aplique este guia de instalação uma vez para cada módulo, com o nome da máquina virtual. Em seguida, pode escolher o servidor primário de cada módulo para repartir a carga entre os dois servidores.

![Cluster Hyper-V ativo-ativo SafeKit: a VM 1 é primária no servidor 1 e a VM 2 no servidor 2, cada uma replicada em tempo real no outro servidor](/images/pt-pt/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-pt-pt app="Hyper-V" mod="hyperv"  %}}
 

## Visão geral da solução SafeKit/Hyper-V {#overview-of-the-safekit--hyper-v-solution}

A solução é descrita aqui: **💡 [Simples Alta Disponibilidade Hyper-V Sem Armazenamento Partilhado (SAN)](</pt-pt/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Instalação da solução SafeKit/Hyper-V no Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Pré-requisitos {#prerequisites}

  * A função Hyper-V está instalada em 2 nós Windows (incluída gratuitamente em todas as versões Windows, incluindo Windows para PC).
  * Aplicações críticas instaladas dentro de uma ou mais máquinas virtuais.
  * Máximo de 32 máquinas virtuais por anfitrião Hyper-V.
  * O total de dados replicados é limitado a alguns terabytes — para além disso, o tempo de resincronização torna-se significativo.
  * Interconexão mínima de 1 Gb/s entre nós (10 Gb/s recomendado para resincronização mais rápida).
  * A redundância de IP requer que ambos os nós estejam na mesma LAN ou LAN estendida (L2) — redes L3 com encaminhamento não são suportadas (exceto com [balanceadores de carga em nuvem](</pt-pt/resources/safekit-user-guide-82/#Cloud>) 🛠️).



{{%  insert-safekit-siemens-license-pt-pt  %}}

{{%  insert-safekit-installation-package-windows-pt-pt app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-pt-pt app="Hyper-V" mod="hyperv"  %}}
 

## Configuração passo a passo da solução SafeKit/Hyper-V {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-pt-pt app="Hyper-V" mod="hyperv"  %}}
 

## Demonstração da solução SafeKit/Hyper-V {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-pt-pt  %}}

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}