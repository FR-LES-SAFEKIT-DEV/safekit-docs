---
title: "SafeKit em 30 segundos: alta disponibilidade para Windows e Linux"
canonical: "https://safekit.eviden.com/pt-pt/use-cases/high-availability-software-ha-cluster-windows-linux/"
  description: "O Sam é responsável pelas aplicações críticas. De repente, as aplicações críticas deixam de estar disponíveis! Com failover instantâneo, SafeKit mantém as aplicações disponíveis 24 horas por dia, 7 dias por semana."
category: "use-cases"
lang: "pt-pt"
topics: "Apresentação rápida de 30 segundos do SafeKit, Como o SafeKit mantém as aplicações críticas disponíveis"
hashpart: "30-seconds-elevator-pitch-for-safekit, how-safekit-keeps-critical-applications-available"
translation: "translate_md 2026-11-17.2 | glossaire 2026-11-17.7 | Translation LLM | 50 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/critical-applications-unavailable.jpg"
image_alt: "Falha de servidor com alertas vermelhos em todos os ecrãs: sem alta disponibilidade, as aplicações críticas deixam de estar disponíveis"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "Article"
video:
  id: "VALyiuxI4so"
  name: "SafeKit Pitch: alta disponibilidade 100% software (Português – Portugal)"
  description: "O Sam é responsável pelas aplicações críticas. De repente, as aplicações críticas deixaram de estar disponíveis! Com o failover instantâneo, SafeKit mantém as aplicações disponíveis 24 horas por dia, 7 dias por semana."
  duration: "PT30S"
  uploadDate: "2026-12-27T01:34:02-08:00"
---

# SafeKit em 30 segundos: alta disponibilidade para Windows e Linux {#high-availability-software-for-windows-and-linux}

<div class="hero">

<div class="hero-copy">

## Apresentação rápida de 30 segundos do SafeKit {#30-seconds-elevator-pitch-for-safekit}

🎬 [Vídeo SafeKit: Apresentação em 30 segundos (0:30)](<https://www.youtube.com/watch?v=VALyiuxI4so>)

  * O Sam é responsável pelas aplicações críticas.
  * De repente, as aplicações críticas deixaram de estar disponíveis!
  * Com o failover instantâneo, SafeKit mantém as aplicações disponíveis 24 horas por dia, 7 dias por semana.

</div>

{{< page-video >}}

</div>

## Como o SafeKit mantém as aplicações críticas disponíveis {#how-safekit-keeps-critical-applications-available}

O Sam é responsável pelas aplicações críticas da sua organização: videovigilância, controlo de acessos, SCADA ou software de negócio. Numa manhã, um servidor avaria e todos os ecrãs ficam vermelhos: as aplicações deixam de estar disponíveis e a operação pára.

Com o SafeKit, esta indisponibilidade dura apenas segundos. O SafeKit é uma solução de alta disponibilidade 100% software para Windows e Linux. Funciona em dois servidores padrão, físicos ou virtuais, sem SAN, sem armazenamento partilhado e sem hardware especializado.

Num [cluster mirror](/pt-pt/architectures/file-replication-byte-level-with-failover-mirror-cluster/), o SafeKit replica em tempo real os dados da aplicação do servidor primário para o secundário. Se o primário falhar, o SafeKit reinicia automaticamente a aplicação no secundário, com dados atualizados e o mesmo endereço IP virtual. Os utilizadores voltam a ligar-se sem alterar nada.

Num [cluster farm](/pt-pt/architectures/network-load-balancing-cluster/), o SafeKit distribui o tráfego de rede por vários servidores e retira automaticamente um servidor com falha do balanceamento de carga.

O resultado: failover instantâneo e aplicações críticas que permanecem disponíveis para os utilizadores 24 horas por dia, 7 dias por semana.

{{%  insert-safekit-hub-pt-pt  %}}

{{%  insert-safekit-4-buttons-pt-pt  %}}