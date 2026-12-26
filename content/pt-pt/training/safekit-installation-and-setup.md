---
title: "Instalação e configuração do SafeKit"
canonical: "https://safekit.eviden.com/pt-pt/training/safekit-installation-and-setup/"
description: "A instalação do SafeKit: instalação do pacote, configuração dos nós no cluster e procedimento de atualização."
category: "training"
lang: "pt-pt"
topics: "Ver o vídeo, Resumo, O que vai aprender, Capítulos do vídeo, Descarregar o material, Páginas relacionadas"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "Instalação e configuração do SafeKit"
schemaType: "TechArticle"
trainingui:
  duration: "Duração"
  language: "Idioma"
  subtitles: "Legendas"
  video_language: "Inglês"
  part_of: "Este vídeo faz parte da formação e certificação online gratuitas do SafeKit"
  part_of_link: "formação e certificação online gratuitas do SafeKit"
videos:
  - id: "iP8sd28GBnM"
    name: "Instalação do SafeKit"
    description: "A instalação do SafeKit: instalação do pacote, configuração dos nós no cluster e procedimento de atualização."
    uploadDate: "2026-02-28T00:00:00+01:00"
    duration: 865
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "Visão geral"
        start: 0
      - name: "Pré-requisitos"
        start: 47
      - name: "Instalar o pacote SafeKit"
        start: 223
      - name: "Configurar os nós SafeKit"
        start: 363
      - name: "Atualização"
        start: 647
---

# Instalação e configuração do SafeKit {#safekit-installation-and-setup}

A instalação do SafeKit: instalação do pacote, configuração dos nós no cluster e procedimento de atualização.

## Ver o vídeo {#watch-the-video}

{{< safekit-video >}}

## Resumo {#overview}

O SafeKit é instalado em dois nós, que podem ser máquinas virtuais ou servidores físicos com Windows ou Linux. Este vídeo abrange todo o procedimento, desde os pré-requisitos até à atualização de um cluster existente.

**No Windows**, execute o instalador, selecione **Set console credentials and firewall rules now** e defina uma palavra-passe para o utilizador **admin** da consola SafeKit. Defina a mesma palavra-passe em todos os nós. O diretório de instalação predefinido é `C:/safekit/`: exclua-o das análises do antivírus, juntamente com todas as pastas replicadas.

**No Linux**, descarregue o pacote `safekit_xx.bin` e execute-o para extrair o rpm e o script `safekitinstall`; depois execute `safekitinstall`. Responda **yes** à configuração automática da firewall e defina a palavra-passe da consola web e do utilizador predefinido **admin**, novamente idêntica em todos os nós.

Estão disponíveis pacotes de instalação para Windows Intel 64 bits (EXE e MSI), Linux Intel 64 bits e Linux ARM 64 bits. A versão gratuita inclui todas as funcionalidades do SafeKit, e é possível ativar chaves de licença permanentes no final do período de avaliação sem desinstalar o pacote.

- Versões do sistema operativo suportadas: [A completar]
- Portas de rede a abrir entre os nós: [A completar]
- Direitos de administrador necessários para a instalação: [A completar]

No final do vídeo, os nós estão configurados no cluster SafeKit e sabe como atualizar o SafeKit. Para a instalação de uma aplicação específica, siga os [guias de instalação rápida](/pt-pt/quick-install/).

## O que vai aprender {#what-you-will-learn}

- Os pré-requisitos a verificar antes de instalar
- Como instalar o pacote SafeKit
- Como configurar os nós SafeKit
- Como atualizar o SafeKit

## Capítulos do vídeo {#chapters}

Clique num capítulo para abrir o vídeo neste ponto no YouTube.

{{< safekit-video-chapters >}}

## Descarregar o material {#download}

- [Diapositivos PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [Plataforma de formação SafeKit, com questionários e certificação gratuita](<https://training.my.evidian.com/>)

## Páginas relacionadas {#related}

- [Guias de instalação rápida do SafeKit](/pt-pt/quick-install/)
- [Instalar SafeKit: alta disponibilidade de Windows (mirror.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Instalar SafeKit: alta disponibilidade de Linux (mirror.safe)](/pt-pt/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [Guia do utilizador SafeKit 8.2](/pt-pt/resources/safekit-user-guide-82/)
- [Avaliação gratuita SafeKit](/pt-pt/resources/safekit-free-trial/)
- [Todos os vídeos de formação SafeKit](/pt-pt/training/)

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}
