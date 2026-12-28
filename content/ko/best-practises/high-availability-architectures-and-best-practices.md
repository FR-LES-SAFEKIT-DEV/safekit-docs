---
title: "고가용성 아키텍처 및 모범 사례"
canonical: "https://safekit.eviden.com/ko/best-practises/high-availability-architectures-and-best-practices/"
description: "고가용성 아키텍처 및 애플리케이션 클러스터링을 위한 모범 사례: mirror 및 farm 클러스터, 복제, 장애 조치."
category: "best-practises"
lang: "ko"
topics: "고가용성 아키텍처와 모범 사례는 무엇인가요?, 고가용성 아키텍처 및 모범 사례에 대한 비교표"
hashpart: "what-are-the-high-availability-architectures-and-the-best-practices, comparative-tables-on-high-availability-architectures-and-best-practices"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.23 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-high-availability-architectures-and-best-practices.jpg"
display_image: "/images/en/safekit-high-availability-architectures-and-best-practices.webp"
image_alt: "고가용성 아키텍처와 소프트웨어 클러스터링 모범 사례: 복제된 두 서버 클러스터를 위한 점검 목록"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
---

# 고가용성 아키텍처 및 모범 사례 {#high-availability-architectures-and-best-practices}

<div class="hero">

<div class="hero-copy">

애플리케이션 클러스터링을 위한 고가용성 아키텍처와 모범 사례: mirror 및 farm 클러스터, 복제와 장애 조치를 SafeKit 예시로 설명합니다.

</div>

![고가용성 아키텍처와 소프트웨어 클러스터링 모범 사례: 복제된 두 서버 클러스터를 위한 점검 목록](/images/en/safekit-high-availability-architectures-and-best-practices.webp)

</div>

![복제, 장애 조치 및 부하 분산을 제공하는 SafeKit mirror 및 farm 고가용성 아키텍처](/images/ko/high-availability-architectures-and-best-practices.svg "w:728")

## 고가용성 아키텍처와 모범 사례는 무엇인가요? {#what-are-the-high-availability-architectures-and-the-best-practices}

### 개요 {#overview}

이 글에서는 다양한 고가용성 아키텍처와 각 아키텍처의 장단점을 제시하여 모범 사례를 살펴봅니다.


다음 비교표는 고가용성 소프트웨어인 SafeKit의 아키텍처와 모범 사례를 자세히 설명합니다.

### 고가용성 아키텍처란 무엇인가요? {#what-are-the-high-availability-architectures}

[고가용성](<https://www.techtarget.com/it-infrastructure/definition/What-is-high-availability-HA-Definition-and-guide>) 아키텍처에는 데이터베이스와 같은 백엔드 애플리케이션용과 웹 서비스와 같은 프런트엔드 애플리케이션용의 두 가지 유형이 있습니다.

백엔드의 고가용성 아키텍처는 2개의 서버를 기반으로 합니다. 서버는 데이터를 공유하거나 복제합니다. 하드웨어 또는 소프트웨어 장애가 발생하면 자동 장애 조치를 통해 다른 서버에서 애플리케이션이 다시 시작됩니다.

프런트엔드의 고가용성 아키텍처는 서버 <span class="notranslate farm-term" translate="no">farm</span> (2개 이상의 서버)을 기반으로 합니다. 부하 분산은 하드웨어 또는 소프트웨어로 이루어지며, TCP 세션을 farm 내의 사용 가능한 서버로 분산합니다.

또한 애플리케이션 수준 또는 가상 머신 수준에서 고가용성 중 하나를 선택해야 합니다.

### 모범 사례는 무엇인가요? {#what-are-the-best-practices}

이 글에서는 다음을 비교하여 고가용성 아키텍처의 모범 사례를 살펴봅니다:

  * [소프트웨어 클러스터링 vs 하드웨어 클러스터링](</ko/best-practises/clustering-software-vs-hardware-clustering/>)
  * [비공유(shared-nothing) 아키텍처 vs 공유 디스크 아키텍처](</ko/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/>)
  * [애플리케이션 대 가상 머신 고가용성](</ko/best-practises/vm-ha-vs-application-ha/>)
  * [고가용성 vs 내결함성](</ko/best-practises/high-availability-cluster-vs-fault-tolerant-system/>)
  * [동기식 복제 대 비동기식 복제](</ko/best-practises/synchronous-replication-vs-asynchronous-replication/>)
  * [파일 복제 vs 디스크 복제](</ko/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>)
  * [데이터 복제 기술](</ko/best-practises/data-replication-techniques/>)
  * [RPO 및 RTO 예시](</ko/best-practises/what-is-rpo-and-rto-with-examples/>)
  * [스플릿 브레인과 쿼럼](</ko/best-practises/heartbeat-failover-quorum-windows-linux-cluster/>)
  * [가상 IP 주소](</ko/best-practises/how-a-virtual-ip-address-works/>)


## 고가용성 아키텍처 및 모범 사례에 대한 비교표 {#comparative-tables-on-high-availability-architectures-and-best-practices}


{{%  insert-safekit-software-vs-hardware-table-ko  %}}

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}