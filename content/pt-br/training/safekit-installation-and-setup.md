---
title: "Instalação e configuração do SafeKit"
canonical: "https://safekit.eviden.com/pt-br/training/safekit-installation-and-setup/"
description: "A instalação do SafeKit: instalação do pacote, configuração dos nós no cluster e procedimento de atualização."
category: "training"
lang: "pt-br"
topics: "Assista ao vídeo, Visão geral, O que você vai aprender, Capítulos do vídeo, Baixar o material, Páginas relacionadas"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/iP8sd28GBnM/maxresdefault.jpg"
image_alt: "Instalação e configuração do SafeKit"
schemaType: "TechArticle"
trainingui:
  duration: "Duração"
  language: "Idioma"
  subtitles: "Legendas"
  video_language: "Inglês"
  part_of: "Este vídeo faz parte do treinamento e da certificação online gratuitos do SafeKit"
  part_of_link: "Este vídeo faz parte do treinamento e da certificação online gratuitos do SafeKit"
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

## Assista ao vídeo {#watch-the-video}

{{< safekit-video >}}

## Visão geral {#overview}

O SafeKit é instalado em dois nós, que podem ser máquinas virtuais ou servidores físicos com Windows ou Linux. Este vídeo cobre todo o procedimento, dos pré-requisitos à atualização de um cluster existente.

**No Windows**, execute o instalador, selecione **Set console credentials and firewall rules now** e defina uma senha para o usuário **admin** do console do SafeKit. Defina a mesma senha em todos os nós. O diretório de instalação padrão é `C:/safekit/`: exclua-o das verificações do antivírus, junto com todas as pastas replicadas.

**No Linux**, baixe o pacote `safekit_xx.bin` e execute-o para extrair o rpm e o script `safekitinstall`; em seguida, execute `safekitinstall`. Responda **yes** à configuração automática do firewall e defina a senha do console web e do usuário padrão **admin**, novamente idêntica em todos os nós.

Os pacotes de instalação estão disponíveis para Windows Intel 64 bits (EXE e MSI), Linux Intel 64 bits e Linux ARM 64 bits. A versão gratuita inclui todos os recursos do SafeKit, e as chaves de licença permanentes podem ser ativadas ao final do período de avaliação sem desinstalar o pacote.

- Versões compatíveis do sistema operacional: [A ser concluído]
- Portas de rede a abrir entre os nós: [A ser concluído]
- Direitos de administrador necessários para a instalação: [A ser concluído]

Ao final do vídeo, os nós estão configurados no cluster SafeKit e você sabe como atualizar o SafeKit. Para a instalação de uma aplicação específica, siga os [guias de instalação rápida](/pt-br/quick-install/).

## O que você vai aprender {#what-you-will-learn}

- Os pré-requisitos a verificar antes de instalar
- Como instalar o pacote SafeKit
- Como configurar os nós SafeKit
- Como atualizar o SafeKit

## Capítulos do vídeo {#chapters}

Clique em um capítulo para abrir o vídeo neste ponto no YouTube.

{{< safekit-video-chapters >}}

## Baixar o material {#download}

- [Slides do PowerPoint (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/3-install-setup-en.pptx>)
- [Plataforma de treinamento do SafeKit, com quizzes e certificação gratuita](<https://training.my.evidian.com/>)

## Páginas relacionadas {#related}

- [Guias de instalação rápida do SafeKit](/pt-br/quick-install/)
- [Instalar SafeKit para alta disponibilidade de Windows (mirror.safe)](/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-windows-application-with-real-time-replication-and-failover/)
- [Instalar SafeKit para alta disponibilidade de Linux (mirror.safe)](/pt-br/quick-install/safekit-quick-installation-guide-for-a-new-linux-application-with-real-time-replication-and-failover/)
- [Guia do usuário do SafeKit 8.2](/pt-br/resources/safekit-user-guide-82/)
- [Avaliação gratuita do SafeKit](/pt-br/resources/safekit-free-trial/)
- [Todos os vídeos de treinamento do SafeKit](/pt-br/training/)

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}
