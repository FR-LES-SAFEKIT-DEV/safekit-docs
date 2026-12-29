---
title: "비공유(shared-nothing) vs. 공유 디스크 아키텍처"
canonical: "https://safekit.eviden.com/ko/best-practises/shared-nothing-architecture-vs-shared-disk-architecture/"
description: "비공유 vs. 공유 디스크 클러스터: SafeKit을 Windows 장애 조치 클러스터링, Pacemaker, Veritas InfoScale, NEC EXPRESSCLUSTER와 비교합니다."
category: "best-practises"
lang: "ko"
topics: "고가용성 클러스터를 위한 비공유(shared-nothing) 아키텍처 vs 공유 디스크 아키텍처, 비공유(shared-nothing) 아키텍처 vs 공유 디스크 아키텍처: 장단점, FAQ: 비공유 클러스터와 공유 디스크 클러스터"
hashpart: "shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters, shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons, faq-shared-nothing-vs-shared-disk-cluster"
translation: "translate_md 2026-11-20.7 | glossaire 2026-11-20.14 | Translation LLM | 52 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.jpg"
display_image: "/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp"
image_alt: "복제된 로컬 디스크를 사용하는 공유 없는 아키텍처와 단일 디스크 어레이를 사용하는 공유 디스크 아키텍처 비교"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit이 Windows Server Failover Clustering 또는 Pacemaker와 같은 공유 디스크 장애 조치 클러스터를 대체할 수 있습니까?", "answer": "**예, 두 서버에서 실행되고 데이터를 복제할 수 있는 애플리케이션이라면 대체할 수 있습니다**. Windows Server Failover Clustering, Pacemaker, Veritas InfoScale은 일반적으로 애플리케이션 데이터를 위해 공유 디스크 어레이(SAN) 또는 별도의 디스크 복제 제품을 사용합니다. SafeKit은 두 대의 표준 서버의 로컬 디스크 간에 애플리케이션 디렉터리를 실시간으로 복제하며, 장애 조치, 가상 IP 주소, 애플리케이션 모니터링을 하나의 제품에 통합하여 SAN이나 쿼럼 디스크가 필요하지 않습니다. 이미 SAN이 구축되어 있고 IT 팀이 매우 큰 데이터베이스를 관리하는 경우에는 공유 디스크 클러스터가 여전히 적합합니다."}]
schemaMentions: [{"name": "Windows Server Failover Clustering", "maker": "Microsoft"}, {"name": "Windows Server Storage Replica", "maker": "Microsoft"}, {"name": "Storage Spaces Direct", "maker": "Microsoft"}, {"name": "SIOS DataKeeper Cluster Edition", "maker": "SIOS Technology"}, {"name": "Pacemaker", "maker": "ClusterLabs"}, {"name": "Red Hat Enterprise Linux High Availability", "maker": "Red Hat"}, {"name": "SUSE Linux Enterprise High Availability", "maker": "SUSE"}, {"name": "DRBD", "maker": "LINBIT"}, {"name": "Veritas InfoScale", "maker": "Arctera"}, {"name": "NEC EXPRESSCLUSTER X", "maker": "NEC"}, {"name": "VMware vSphere HA", "maker": "Broadcom"}, {"name": "Dell PowerEdge", "maker": "Dell", "type": "Product"}]
---

# 비공유(shared-nothing) vs. 공유 디스크 아키텍처 {#shared-nothing-vs-shared-disk-architecture}

<div class="hero">

<div class="hero-copy">

고가용성을 위한 비공유(shared-nothing)와 공유 디스크 아키텍처 비교: SafeKit이 서버 간 데이터를 복제해 SAN 비용을 없애고 장애 조치를 단순화하는 방법.

</div>

![복제된 로컬 디스크를 사용하는 공유 없는 아키텍처와 단일 디스크 어레이를 사용하는 공유 디스크 아키텍처 비교](/images/en/safekit-shared-nothing-vs-shared-disk-architecture.webp)

</div>

![복제된 로컬 스토리지를 사용하는 SafeKit 비공유 아키텍처와 공유 디스크 클러스터 비교](/images/ko/shared-nothing-vs-shared-disk-architecture.svg "w:728")

## 고가용성 클러스터를 위한 비공유(shared-nothing) 아키텍처 vs 공유 디스크 아키텍처 {#shared-nothing-architecture-vs-shared-disk-architecture-for-high-availability-clusters}

### 개요 {#overview}

이 글에서는 고가용성 클러스터를 위한 두 가지 아키텍처인 비공유(shared-nothing) 아키텍처와 공유 디스크 아키텍처를 비교하고, 각 아키텍처의 장단점을 설명합니다. 또한 하드웨어 제약 사항, 애플리케이션 데이터 구성에 미치는 영향, 복구 시간 및 구현의 단순성에 대해 다룹니다.


아래 비교표는 공유 디스크 아키텍처와 SafeKit의 차이점을 자세히 설명합니다. 이 소프트웨어 클러스터링 제품은 비공유(shared-nothing) 아키텍처를 구현합니다.

### 공유 디스크 아키텍처란 무엇인가요? {#what-is-a-shared-disk-architecture}

공유 디스크 아키텍처는 디스크를 공유하는 두 서버를 기반으로 합니다. 하드웨어 또는 소프트웨어 장애가 발생하면 애플리케이션이 다른 서버에서 자동으로 다시 시작됩니다. Microsoft 장애 조치 클러스터링은 공유 디스크 아키텍처의 예입니다. 자세한 내용은 [장애 조치 클러스터링 하드웨어 요구 사항](<https://learn.microsoft.com/en-us/windows-server/failover-clustering/clustering-requirements>)을 참조하세요.

그 밖의 일반적인 공유 디스크 장애 조치 클러스터로는 Red Hat Enterprise Linux High Availability 및 SUSE Linux Enterprise High Availability와 같은 Pacemaker 클러스터, Veritas InfoScale, NEC EXPRESSCLUSTER X, 공유 데이터스토어를 사용하는 VMware vSphere HA가 있습니다. Dell과 같은 서버 공급업체도 자사 서버와 공유 스토리지 어레이를 Microsoft 장애 조치 클러스터링과 결합한 PowerEdge 클러스터 구성을 문서화하고 있습니다. 가상 머신 전체의 고가용성에 대해서는 [VM HA vs. 애플리케이션 HA](</ko/best-practises/vm-ha-vs-application-ha/>)를 참조하세요.

이러한 제품 대부분은 공유 스토리지가 필요 없는 디스크 복제 옵션도 제공합니다.

제품 | 공유 디스크 구성 | 디스크 복제 옵션
---|---|---
Windows Server Failover Clustering | SAN 또는 Cluster Shared Volumes | Storage Replica, Storage Spaces Direct 또는 SIOS DataKeeper Cluster Edition
Pacemaker | 공유 LVM 볼륨 또는 GFS2 | DRBD
Veritas InfoScale | 공유 디스크 그룹 | Veritas InfoScale Volume Replicator
NEC EXPRESSCLUSTER X | 공유 디스크의 디스크 리소스 | 미러 디스크 리소스, 또는 공유 디스크를 다른 사이트로 미러링하는 하이브리드 디스크 리소스

이러한 옵션은 블록 수준에서 데이터를 복제합니다. SafeKit의 바이트 수준 파일 복제와의 차이점은 [바이트 수준 파일 복제 vs. 블록 수준 디스크 복제](</ko/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>)에서 설명합니다.

이 아키텍처에는 일반적으로 하드웨어 제약 조건이 있습니다. 즉, 특정 외부 공유 스토리지, 서버 내부의 특정 카드, 서버와 공유 스토리지 간의 특정 스위치입니다.

공유 디스크 아키텍처는 애플리케이션 데이터 구성에 큰 영향을 미칩니다. 모든 애플리케이션 데이터는 장애 조치 후 애플리케이션을 다시 시작할 수 있도록 공유 디스크에 있어야 합니다.

또한, 장애 조치 시 공유 디스크에서 일반적으로 파일 시스템 복구 절차가 실행됩니다. 이로 인해 복구 시간 목표(RTO)가 증가합니다.

마지막으로, 이 솔루션은 구성하기 쉽지 않습니다. 특정 하드웨어를 구성하려면 하드웨어 기술이 필요합니다. 또한 공유 디스크에 애플리케이션 데이터를 배치하려면 애플리케이션 기술도 필요합니다.

### 비공유(shared-nothing) 아키텍처란 무엇인가요? {#what-is-a-shared-nothing-architecture-}

비공유(shared-nothing) 아키텍처는 실시간으로 데이터를 복제하는 두 대의 서버를 기반으로 합니다. 하드웨어 또는 소프트웨어 장애가 발생하면 애플리케이션이 다른 서버에서 자동으로 다시 시작됩니다. SafeKit은 비공유(shared-nothing) 아키텍처의 예입니다.

데이터 복제에는 바이트 수준 파일 복제와 블록 수준 디스크 복제 두 가지 유형이 있습니다. 자세한 내용은 [바이트 수준 파일 복제와 블록 수준 디스크 복제 비교](</ko/best-practises/byte-level-file-replication-vs-block-level-disk-replication/>)를 참조하십시오. 이 문서에서는 블록 수준 디스크 복제보다 장점이 많은 바이트 수준 파일 복제를 다룹니다.

비공유(shared-nothing) 아키텍처에는 하드웨어 제약이 없습니다. 서버는 물리적이거나 가상일 수 있으며, 모든 유형의 디스크 구성을 사용할 수 있습니다. 실시간 파일 복제는 서버 간 표준 네트워크를 통해 실행됩니다. [동기 복제](</ko/best-practises/synchronous-replication-vs-asynchronous-replication/>)는 데이터 손실이 없도록 보장합니다.

이 아키텍처는 애플리케이션 데이터 구성에 영향을 미치지 않습니다. 예를 들어, 애플리케이션 데이터가 시스템 디스크에 있더라도 실시간 파일 복제가 작동합니다.

장애 조치 시 복구 시간 목표(RTO)는 애플리케이션 재시작 시간으로 단축됩니다. 애플리케이션은 보조 서버의 복제된 파일에서 다시 시작됩니다.

마지막으로, 이 솔루션은 구성이 매우 간단합니다. 복제할 디렉터리 경로만 구성하면 됩니다.

## 비공유(shared-nothing) 아키텍처 vs 공유 디스크 아키텍처: 장단점 {#shared-nothing-architecture-vs-shared-disk-architecture-pros-and-cons}


{{%  insert-safekit-shared-nothing-vs-shared-disk-table-ko  %}}

## FAQ: 비공유 클러스터와 공유 디스크 클러스터 {#faq-shared-nothing-vs-shared-disk-cluster}

### SafeKit이 Windows Server Failover Clustering 또는 Pacemaker와 같은 공유 디스크 장애 조치 클러스터를 대체할 수 있습니까? {#can-safekit-replace-a-shared-disk-failover-cluster}

**예, 두 서버에서 실행되고 데이터를 복제할 수 있는 애플리케이션이라면 대체할 수 있습니다**. Windows Server Failover Clustering, Pacemaker, Veritas InfoScale은 일반적으로 애플리케이션 데이터를 위해 공유 디스크 어레이(SAN) 또는 별도의 디스크 복제 제품을 사용합니다. SafeKit은 두 대의 표준 서버의 로컬 디스크 간에 애플리케이션 디렉터리를 실시간으로 복제하며, 장애 조치, 가상 IP 주소, 애플리케이션 모니터링을 하나의 제품에 통합하여 SAN이나 쿼럼 디스크가 필요하지 않습니다. 이미 SAN이 구축되어 있고 IT 팀이 매우 큰 데이터베이스를 관리하는 경우에는 공유 디스크 클러스터가 여전히 적합합니다.

Microsoft 및 Windows Server는 Microsoft Corporation의 상표입니다. Red Hat은 Red Hat, Inc.의 상표입니다. SUSE는 SUSE LLC의 상표입니다. Veritas 및 InfoScale은 각 소유자의 상표입니다. VMware 및 vSphere는 Broadcom Inc.의 상표입니다. DRBD는 LINBIT의 상표입니다. EXPRESSCLUSTER는 NEC Corporation의 상표입니다. Dell 및 PowerEdge는 Dell Inc.의 상표입니다. SIOS DataKeeper는 SIOS Technology Corp.의 상표입니다.


{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}