---
title: "Instalar SafeKit: alta disponibilidad de Hyper-V (hyperv.safe)"
canonical: "https://safekit.eviden.com/es/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Guía paso a paso: instale el módulo SafeKit hyperv.safe para alta disponibilidad a nivel de VM, con replicación y conmutación por error de VM Hyper-V."
category: "quick-install"
lang: "es"
topics: "Guía de instalación rápida de alta disponibilidad para Hyper-V, Limitaciones de la alta disponibilidad de SafeKit, Descripción general de la solución SafeKit/Hyper-V, Instalación de la solución SafeKit/Hyper-V en Windows (hyperv.safe), Configuración paso a paso de la solución SafeKit/Hyper-V, Demostración de la solución SafeKit/Hyper-V"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 31 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Alta disponibilidad de máquinas virtuales con SafeKit: máquinas virtuales replicadas entre dos hosts de hipervisor y reiniciadas en el segundo tras un fallo"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Instalar SafeKit: alta disponibilidad de Hyper-V (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Guía paso a paso: instale el módulo SafeKit hyperv.safe para alta disponibilidad a nivel de VM, con replicación y conmutación por error de VM Hyper-V entre dos servidores.

</div>

![Alta disponibilidad de máquinas virtuales con SafeKit: máquinas virtuales replicadas entre dos hosts de hipervisor y reiniciadas en el segundo tras un fallo](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Instalar SafeKit: alta disponibilidad de Hyper-V (hyperv.safe)](/images/es/safekit-vm-repli-720-720-install.svg "w:512")

Para ejecutar varias máquinas virtuales en un clúster activo-activo, despliegue el módulo **hyperv.safe** varias veces con nombres diferentes, un módulo por máquina virtual. Aplique esta guía de instalación una vez para cada módulo, con el nombre de la máquina virtual. A continuación, puede elegir el servidor primario de cada módulo para repartir la carga entre los dos servidores.

![Clúster Hyper-V activo-activo de SafeKit: la VM 1 es primaria en el servidor 1 y la VM 2 en el servidor 2, cada una replicada en tiempo real en el otro servidor](/images/es/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-es app="Hyper-V" mod="hyperv"  %}}
 

## Descripción general de la solución SafeKit/Hyper-V {#overview-of-the-safekit--hyper-v-solution}

La solución se describe aquí: **💡 [Alta disponibilidad sencilla Hyper-V sin almacenamiento compartido (SAN)](</es/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Instalación de la solución SafeKit/Hyper-V en Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Requisitos previos {#prerequisites}

  * El rol de Hyper-V está instalado en 2 nodos Windows (incluido de forma gratuita en todas las versiones Windows, incluida Windows para PC).
  * Aplicaciones críticas instaladas en una o varias máquinas virtuales.
  * Máximo de 32 máquinas virtuales por host Hyper-V.
  * Los datos replicados totales se limitan a unos pocos terabytes; más allá de esto, el tiempo de resincronización se vuelve significativo.
  * Interconexión mínima de 1 Gb/s entre nodos (se recomiendan 10 Gb/s para una resincronización más rápida).
  * La conmutación por error de IP requiere que ambos nodos estén en la misma LAN o LAN extendida (L2); las redes L3 enrutadas no son compatibles (excepto con [balanceadores de carga en la nube](</es/resources/safekit-user-guide-82/#Cloud>) 🛠️).



{{%  insert-safekit-siemens-license-es  %}}

{{%  insert-safekit-installation-package-windows-es app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-es app="Hyper-V" mod="hyperv"  %}}
 

## Configuración paso a paso de la solución SafeKit/Hyper-V {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-es app="Hyper-V" mod="hyperv"  %}}
 

## Demostración de la solución SafeKit/Hyper-V {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-es  %}}

{{%  insert-safekit-hub-es  %}}

{{%  insert-safekit-4-buttons-es  %}}