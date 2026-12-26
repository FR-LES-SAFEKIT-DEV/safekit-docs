---
title: "Installation et configuration de SafeKit"
canonical: "https://safekit.eviden.com/fr/training/safekit-installation-and-setup/"
description: "L'installation de SafeKit : installation du package, configuration des nœuds du cluster et procédure de mise à niveau."
category: "training"
lang: "fr"
topics: "Regarder la vidéo, Présentation, Ce que vous allez apprendre, Chapitres de la vidéo, Télécharger le support, Pages associées"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "Installation et configuration de SafeKit"
schemaType: "TechArticle"
trainingui:
  duration: "Durée"
  language: "Langue"
  subtitles: "Sous-titres"
  video_language: "Anglais"
  part_of: "Cette vidéo fait partie de la formation et certification en ligne gratuite SafeKit"
  part_of_link: "formation et certification en ligne gratuite SafeKit"
videos:
  - id: "iP8sd28GBnM"
    name: "Installation de SafeKit"
    description: "L'installation de SafeKit : installation du package, configuration des nœuds du cluster et procédure de mise à niveau."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Présentation"
        start: 0
      - name: "Prérequis"
        start: 47
      - name: "Installer le package SafeKit"
        start: 223
      - name: "Configurer les nœuds SafeKit"
        start: 363
      - name: "Mise à niveau"
        start: 647
---

# Installation et configuration de SafeKit {#safekit-installation-and-setup}

L'installation de SafeKit : installation du package, configuration des nœuds du cluster et procédure de mise à niveau.

## Regarder la vidéo {#watch-the-video}

{{< safekit-video >}}

## Présentation {#overview}

SafeKit s'installe sur deux nœuds, qui peuvent être des machines virtuelles ou des serveurs physiques sous Windows ou Linux. Cette vidéo couvre toute la procédure, des prérequis à la mise à niveau d'un cluster existant.

**Sous Windows**, lancez le programme d'installation, sélectionnez **Set console credentials and firewall rules now**, puis définissez un mot de passe pour l'utilisateur **admin** de la console SafeKit. Définissez le même mot de passe sur tous les nœuds. Le répertoire d'installation par défaut est `C:/safekit/` : excluez-le des analyses antivirus, ainsi que tous les dossiers répliqués.

**Sous Linux**, téléchargez le package `safekit_xx.bin` et exécutez-le pour extraire le rpm et le script `safekitinstall`, puis exécutez `safekitinstall`. Répondez **yes** à la configuration automatique du pare-feu et définissez le mot de passe de la console web et de l'utilisateur par défaut **admin**, là encore identique sur tous les nœuds.

Des packages d'installation sont disponibles pour Windows Intel 64 bits (EXE et MSI), Linux Intel 64 bits et Linux ARM 64 bits. La version gratuite inclut toutes les fonctionnalités de SafeKit, et des clés de licence permanentes peuvent être activées à la fin de la période d'essai sans désinstaller le package.

- Versions de système d'exploitation prises en charge : [À compléter]
- Ports réseau à ouvrir entre les nœuds : [À compléter]
- Droits d'administrateur requis pour l'installation : [À compléter]

À la fin de la vidéo, les nœuds sont configurés dans le cluster SafeKit et vous savez comment mettre à niveau SafeKit. Pour l'installation d'une application spécifique, suivez les [guides d'installation rapide](/fr/quick-install/).

## Ce que vous allez apprendre {#what-you-will-learn}

- Les prérequis à vérifier avant l'installation
- Comment installer le package SafeKit
- Comment configurer les nœuds SafeKit
- Comment mettre à niveau SafeKit

## Chapitres de la vidéo {#chapters}

Cliquez sur un chapitre pour ouvrir la vidéo à ce moment précis sur YouTube.

{{< safekit-video-chapters >}}

## Télécharger le support {#download}

- [Diapositives PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [Plateforme de formation SafeKit, avec quiz et certification gratuite](<https://training.my.evidian.com/>)

## Pages associées {#related}

- [Guides d’installation rapide de SafeKit](/fr/quick-install/)
- [Installer SafeKit pour la haute disponibilité Windows (mirror.safe)](/fr/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Installer SafeKit pour la haute disponibilité Linux (mirror.safe)](/fr/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [Guide de l’utilisateur de SafeKit 8.2](/fr/resources/safekit-user-guide-82/)
- [Essai gratuit de SafeKit](/fr/resources/safekit-free-trial/)
- [Toutes les vidéos de formation SafeKit](/fr/training/)

{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}
