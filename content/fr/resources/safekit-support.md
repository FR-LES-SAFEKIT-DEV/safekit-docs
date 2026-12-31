---
title: "Support SafeKit et assistant IA"
canonical: "https://safekit.eviden.com/fr/resources/safekit-support/"
description: "Obtenez de l’aide SafeKit auprès d’un assistant IA ou du serveur SafeKit MCP. Découvrez le support, la déclaration d’incidents, la formation et la certification."
category: "resources"
lang: "fr"
topics: "Utiliser SafeKit avec un assistant IA, Utiliser le serveur MCP SafeKit, Support et maintenance standard, Programme gratuit de formation et de certification"
hashpart: "ai-support, mcp-server, standard-support, training"
image: "/images/en/safekit-support.jpg"
display_image: "/images/en/safekit-support.webp"
image_alt: "Support SafeKit assisté par IA : un assistant IA analyse un snapshot du cluster, en complément du support et de la maintenance standard"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "WebPage"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
---

# Support SafeKit et assistant IA {#safekit-support-and-ai-assistant}

<div class="hero">

<div class="hero-copy">

Obtenez de l’aide pour SafeKit avec un assistant IA ou le serveur MCP SafeKit. Découvrez le support, le signalement des incidents, la formation en ligne gratuite et la certification.

</div>

![Support SafeKit assisté par IA : un assistant IA analyse un snapshot du cluster, en complément du support et de la maintenance standard](/images/en/safekit-support.webp)

</div>

## 🤖 Utiliser SafeKit avec un assistant IA {#ai-support}

  1. Ouvrez un assistant IA tel que Claude, ChatGPT ou GitHub Copilot.
  2. Collez le contenu de [llms.txt](</llms.txt>) dans la conversation. Si le copier-coller ne fonctionne pas bien, enregistrez le fichier sur votre PC, puis importez-le dans le chatbot.
  3. Pour vérifier que l’assistant peut utiliser la base de connaissances SafeKit, demandez : `What is the default value of maxloop in SafeKit?`
  4. La réponse doit être `3`.
  5. Vous pouvez également poser des questions sur :
     * Les ventes et l’avant-vente
     * Les étapes d’installation
     * La configuration
     * Le dépannage
     * L’analyse des journaux

## 🔌 Utiliser le serveur MCP SafeKit {#mcp-server}

Le serveur MCP SafeKit connecte les assistants IA à la documentation SafeKit. Il peut également analyser les snapshots SafeKit.

Des guides de configuration sont disponibles pour VS Code, Claude Desktop et GitHub Copilot Desktop.

Installation :

  1. Téléchargez et décompressez [safekit-mcpserver.zip](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/download/v1.0.0/safekit-mcpserver.zip>).
  2. Suivez les instructions du fichier `INSTALL.md` inclus.

Utilisation :

  1. Posez des questions sur SafeKit à l’assistant. Le serveur MCP recherche dans la documentation d’avant-vente et la documentation technique stockées dans ChromaDB.
  2. Pour examiner un cluster, fournissez les snapshots des deux serveurs. Demandez à l’assistant d’expliquer l’état du cluster.

Les snapshots SafeKit peuvent contenir des données personnelles, telles que des adresses IP. Consultez le [Guide d’utilisation SafeKit 8.2](<https://safekit.eviden.com/resources/safekit-user-guide-82/#_Anonymised_snapshot>) pour savoir comment anonymiser un snapshot. L’anonymisation supprime de nombreux fichiers ; l’analyse d’un snapshot anonymisé peut donc être moins détaillée.

Pour en savoir plus : [version 1.0.0 du serveur MCP SafeKit](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-ai/releases/tag/v1.0.0>)

## Support et maintenance standard {#standard-support}

Après paiement des frais de support et de maintenance applicables, l’utilisateur final a droit aux services à distance suivants :

  * Jusqu’à quatre contacts techniques désignés peuvent utiliser le site Web du Centre de support européen pour signaler un incident ou demander de l’aide. Le site Web est disponible 24 heures sur 24, 7 jours sur 7 et 365 jours par an.
  * Le support en ligne est disponible du lundi au vendredi, de 9 h à 17 h, selon le fuseau horaire local du Centre d’appels européen.
  * Ces contacts peuvent également accéder à une base de connaissances, à une FAQ et à d’autres ressources en ligne.
  * Eviden accuse réception de chaque incident signalé dans un délai de quatre heures ouvrées du Centre de support.
  * Les Service Packs, mises à jour et mises à niveau du Produit sous licence sont fournis sans frais supplémentaires.
  * L’utilisateur final peut obtenir de nouvelles clés de licence sans frais supplémentaires si les noms d’hôte des serveurs sous licence changent.
  * Une connexion est requise.

[Service d’assistance](<https://customercare.evidian.com/>)

## Programme gratuit de formation et de certification {#training}

SafeKit propose une formation et une certification en ligne gratuites. Le programme couvre la haute disponibilité, l’architecture de cluster, l’installation, la configuration et l’administration. Il comprend les modules `mirror` et `farm`.

  * Étudiez en ligne à votre rythme et à tout moment.
  * Le programme est gratuit.
  * Vous recevez un certificat à la fin de la formation.
  * 12 vidéos (environ 3 heures et 40 minutes) présentent une introduction, des démonstrations, l’installation, la configuration avancée et le dépannage.

[Formation et certification gratuites](</fr/training/>)


{{%  insert-safekit-hub-fr  %}}

{{%  insert-safekit-4-buttons-fr  %}}
