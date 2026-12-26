---
title: "Cluster farm do SafeKit: demonstração de balanceamento de carga de rede"
canonical: "https://safekit.eviden.com/pt-br/training/farm-cluster-network-load-balancing-demo/"
description: "Como o SafeKit implementa um cluster farm com balanceamento de carga de rede e failover automático."
category: "training"
lang: "pt-br"
topics: "Assista ao vídeo, Visão geral, O que você vai aprender, Capítulos do vídeo, Baixar o material, Páginas relacionadas"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/XSMV_eM-jgk/maxresdefault.jpg"
image_alt: "Cluster farm do SafeKit: demonstração de balanceamento de carga de rede"
schemaType: "TechArticle"
trainingui:
  duration: "Duração"
  language: "Idioma"
  subtitles: "Legendas"
  video_language: "Inglês"
  part_of: "Este vídeo faz parte do treinamento e da certificação online gratuitos do SafeKit"
  part_of_link: "Este vídeo faz parte do treinamento e da certificação online gratuitos do SafeKit"
videos:
  - id: "XSMV_eM-jgk"
    name: "SafeKit: implantação de clusters farm de alta disponibilidade"
    description: "Como o SafeKit implementa um cluster farm com balanceamento de carga de rede e failover automático."
    uploadDate: "2026-02-26T00:00:00+01:00"
    duration: 304
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "2 nós com Apache"
        start: 0
      - name: "Configurar o cluster e o módulo farm.safe"
        start: 12
      - name: "Iniciar e testar o balanceamento de carga de rede, failover em caso de falha"
        start: 153
---

# Cluster farm do SafeKit: demonstração de balanceamento de carga de rede {#farm-cluster-network-load-balancing-demo}

Como o SafeKit implementa um cluster farm com balanceamento de carga de rede e failover automático.

## Assista ao vídeo {#watch-the-video}

{{< safekit-video >}}

## Visão geral {#overview}

Como o SafeKit implementa um cluster farm com balanceamento de carga de rede e failover automático.

O cenário usa dois nós executando o servidor web Apache. Você configura o cluster e o módulo farm.safe, inicia o módulo e verifica como o tráfego de rede é distribuído entre os nós. O último capítulo testa o failover quando um nó falha: o nó restante continua atendendo às requisições.

O vídeo é dividido em 3 capítulos: 2 nós com Apache, Configurar o cluster e o módulo farm.safe e Iniciar e testar o balanceamento de carga de rede, failover em caso de falha.

O vídeo tem duração de 5:04 e está em inglês. O vídeo de demonstração usado no vídeo pode ser baixado abaixo. Para ir mais longe, consulte as páginas relacionadas no final desta página ou faça os quizzes gratuitos na plataforma de treinamento do SafeKit.

## O que você vai aprender {#what-you-will-learn}

- Como configurar o cluster e o módulo farm.safe
- Como o balanceamento de carga de rede distribui o tráfego
- Como testar o failover em caso de falha

## Capítulos do vídeo {#chapters}

Clique em um capítulo para abrir o vídeo neste ponto no YouTube.

{{< safekit-video-chapters >}}

## Baixar o material {#download}

- [Vídeo de demonstração (mp4)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/safekit-farm-demo.mp4>)
- [Plataforma de treinamento do SafeKit, com quizzes e certificação gratuita](<https://training.my.evidian.com/>)

## Páginas relacionadas {#related}

- [Cluster farm SafeKit: balanceamento de carga de rede e failover](/pt-br/architectures/network-load-balancing-cluster/)
- [Apache: balanceamento de carga e failover integrados](/pt-br/solutions/apache-load-balancing-failover-2/)
- [Testar o endereço IP virtual de um cluster farm SafeKit](/pt-br/best-practises/test-load-balancing-vip-farm/)
- [Todos os vídeos de treinamento do SafeKit](/pt-br/training/)

{{%  insert-safekit-hub-pt-br  %}}

{{%  insert-safekit-4-buttons-pt-br  %}}
