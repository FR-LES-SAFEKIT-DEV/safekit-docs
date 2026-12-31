---
title: "Installer SafeKit pour la haute disponibilité Hyper-V (hyperv.safe)"
canonical: "https://safekit.eviden.com/fr/quick-install/safekit-quick-installation-guide-with-hyper-v/"
description: "Guide pas à pas : installez le module SafeKit hyperv.safe pour la haute disponibilité des VM, avec réplication et basculement des VM Hyper-V entre deux serveurs."
category: "quick-install"
lang: "fr"
topics: "Guide d’installation rapide de la haute disponibilité pour Hyper-V, Limitations de la haute disponibilité SafeKit, Présentation de la solution SafeKit/Hyper-V, Installation de la solution SafeKit/Hyper-V sous Windows (hyperv.safe), Configuration pas à pas de la solution SafeKit/Hyper-V, Démonstration de la solution SafeKit/Hyper-V"
hashpart: "quick-guide, safekit-ha-limitations, overview-of-the-safekit--hyper-v-solution, installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe, step-by-step-configuration-of-the-safekit--hyper-v-solution, demonstration-of-the-safekit--hyper-v-solution"
translation: "translate_md 2026-11-08.15 | glossaire 2026-11-09.11 | Translation LLM | 38 expressions"
image: "/images/en/safekit-high-availability-solutions-vm.jpg"
display_image: "/images/en/safekit-high-availability-solutions-vm.webp"
image_alt: "Haute disponibilité des machines virtuelles avec SafeKit : machines virtuelles répliquées entre deux hôtes hyperviseurs et redémarrées sur le second après une panne"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# Installer SafeKit pour la haute disponibilité Hyper-V (hyperv.safe) {#install-safekit-for-hyper-v-high-availability-hypervsafe}

<div class="hero">

<div class="hero-copy">

Guide pas à pas : installez le module SafeKit hyperv.safe pour la haute disponibilité des VM, avec réplication et basculement des VM Hyper-V entre deux serveurs.

</div>

![Haute disponibilité des machines virtuelles avec SafeKit : machines virtuelles répliquées entre deux hôtes hyperviseurs et redémarrées sur le second après une panne](/images/en/safekit-high-availability-solutions-vm.webp)

</div>

![Installer SafeKit pour la haute disponibilité Hyper-V (hyperv.safe)](/images/fr/safekit-vm-repli-720-720-install.svg "w:512")

Pour exécuter plusieurs machines virtuelles dans un cluster actif-actif, déployez le module **hyperv.safe** plusieurs fois sous des noms différents, un module par machine virtuelle. Appliquez ce guide d’installation une fois pour chaque module, avec le nom de la machine virtuelle. Vous pouvez ensuite choisir le serveur principal de chaque module pour répartir la charge entre les deux serveurs.

![Cluster Hyper-V actif-actif SafeKit : la VM 1 est principale sur le serveur 1 et la VM 2 sur le serveur 2, chacune répliquée en temps réel sur l’autre serveur](/images/fr/safekit-hyperv-active-active-720-720.svg "w:512")


{{%  insert-safekit-mirror-guide-fr app="Hyper-V" mod="hyperv"  %}}
 

## Présentation de la solution SafeKit/Hyper-V {#overview-of-the-safekit--hyper-v-solution}

La solution est décrite ici : **💡 [Haute disponibilité Hyper-V simplifiée sans stockage partagé (SAN)](</fr/solutions/hyper-v-replication-automatic-failover-load-balancing/>)**

## Installation de la solution SafeKit/Hyper-V sous Windows (hyperv.safe) {#installation-of-the-safekit--hyper-v-solution-on-windows-hypervsafe}

### Prérequis {#prerequisites}

  * Rôle Hyper-V installé sur 2 nœuds Windows (intégré gratuitement dans toutes les versions Windows, y compris Windows pour PC).
  * Applications critiques installées dans une ou plusieurs machines virtuelles.
  * Maximum de 32 machines virtuelles par hôte Hyper-V.
  * Les données répliquées sont limitées à quelques téraoctets. Au-delà, le temps de resynchronisation devient important.
  * Interconnexion d’au moins 1 Gb/s entre les nœuds (10 Gb/s recommandé pour une resynchronisation plus rapide).
  * Le basculement IP nécessite que les deux nœuds soient sur le même LAN ou LAN étendu (L2) — les réseaux L3 routés ne sont pas pris en charge (sauf avec les équilibreurs de charge 🛠️ [cloud](</fr/resources/safekit-user-guide-82/#Cloud>)).



{{%  insert-safekit-siemens-license-fr  %}}

{{%  insert-safekit-installation-package-windows-fr app="Hyper-V" mod="hyperv"  %}}

{{%  insert-safekit-82-installation-module-windows-fr app="Hyper-V" mod="hyperv"  %}}
 

## Configuration pas à pas de la solution SafeKit/Hyper-V {#step-by-step-configuration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-82-hyper-v-configuration-fr app="Hyper-V" mod="hyperv"  %}}
 

## Démonstration de la solution SafeKit/Hyper-V {#demonstration-of-the-safekit--hyper-v-solution}


{{%  insert-safekit-hyperv-video-fr  %}}

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}