---
title: "HA 클러스터 vs. 내결함성 시스템"
canonical: "https://safekit.eviden.com/ko/best-practises/high-availability-cluster-vs-fault-tolerant-system/"
description: "HA 클러스터 vs. 내결함성 시스템: 비용, 복구, 소프트웨어 장애 측면에서 SafeKit을 Stratus ftServer, VMware vSphere FT와 비교합니다."
category: "best-practises"
lang: "ko"
topics: "고가용성과 내결함성의 차이점은 무엇인가요?, 고가용성 및 내결함성의 장단점, FAQ: HA 클러스터와 내결함성 시스템"
hashpart: "what-is-the-difference-between-high-availability-and-fault-tolerance, pros-and-cons-of-high-availability-and-fault-tolerance, faq-ha-cluster-vs-fault-tolerant-server"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-19.25 | Translation LLM | 52 expressions"
image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.jpg"
display_image: "/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp"
image_alt: "두 서버 간 장애 조치를 수행하는 고가용성 클러스터와 동기화되어 작동하는 장애 허용 시스템 비교"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "소프트웨어 HA 클러스터가 Stratus ftServer 또는 VMware vSphere Fault Tolerance를 대체할 수 있나요?", "answer": "**주요 위험에 따라 다릅니다.** Stratus ftServer와 같은 내결함성 서버나 가상 머신용 VMware vSphere Fault Tolerance는 애플리케이션을 다시 시작하지 않고 하드웨어 또는 호스트 장애를 감추도록 설계되었습니다(RTO = 0). Stratus ztC Edge와 everRun에서는 가상 머신마다 다른 노드에서 재시작하는 고가용성 모드와 중단 없는 내결함성 모드 중에서 선택할 수 있습니다. SafeKit과 같은 소프트웨어 HA 클러스터는 약 1분 안에 두 번째 표준 서버에서 애플리케이션을 다시 시작하며, 동기식 복제 덕분에 데이터 손실이 없습니다. 또한 소프트웨어 장애에도 대응하고 서버를 한 대씩 업데이트할 수 있습니다."}]
schemaMentions: [{"name": "Stratus ftServer", "maker": "Stratus Technologies", "type": "Product"}, {"name": "VMware vSphere Fault Tolerance", "maker": "Broadcom"}, {"name": "Stratus ztC Edge", "maker": "Penguin Solutions", "type": "Product"}, {"name": "Stratus everRun", "maker": "Penguin Solutions", "type": "Product"}]
---

# HA 클러스터 vs. 내결함성 시스템 {#ha-cluster-vs-fault-tolerant-system}

<div class="hero">

<div class="hero-copy">

HA 클러스터와 내결함성 시스템 비교: 비용, 복구, 소프트웨어 장애 대비 보호를 비교하고 SafeKit이 표준 서버에서 작동하는 방식을 알아보세요.

</div>

![두 서버 간 장애 조치를 수행하는 고가용성 클러스터와 동기화되어 작동하는 장애 허용 시스템 비교](/images/en/safekit-high-availability-cluster-vs-fault-tolerant-system.webp)

</div>

![SafeKit 고가용성 클러스터와 내결함성 시스템 비교: 애플리케이션 재시작과 하드웨어 장애 시 무중단 전환](/images/ko/high-availability-cluster-vs-fault-tolerant-system.svg "w:728")

## 고가용성과 내결함성의 차이점은 무엇인가요? {#what-is-the-difference-between-high-availability-and-fault-tolerance}

### 개요 {#overview}

이 글에서는 하드웨어 제약, 소프트웨어 오류, RTO 및 RPO를 살펴보면서 고가용성 클러스터와 내결함성 시스템의 장단점을 비교합니다.

다음 비교표는 내결함성 시스템과 SafeKit 고가용성 소프트웨어의 차이점을 자세히 설명합니다.

내결함성 시스템의 예로는 Stratus ftServer와 같은 내결함성 서버가 있으며, 이 서버는 중복된 하드웨어 구성 요소를 단일 시스템 내에서 록스텝(lockstep) 방식으로 실행합니다. 엣지 및 산업 현장용 2노드 플랫폼인 Stratus ztC Edge와 표준 x86 서버용 소프트웨어 버전인 Stratus everRun은 가상 머신을 고가용성 모드(VM이 다른 노드에서 재시작) 또는 내결함성 모드(VM이 중단 없이 다른 노드에서 계속 실행)로 보호합니다. VMware vSphere Fault Tolerance는 같은 원리를 가상 머신에 적용하여, 다른 호스트에서 실행되는 보조 VM을 기본 VM과 지속적으로 동기화합니다. SafeKit은 두 대의 표준 서버에서 실행되는 소프트웨어 고가용성 클러스터입니다.

### 고가용성이란 무엇인가요? {#what-is-high-availability}

고가용성 클러스터는 두 개의 서버를 기반으로 합니다. 하드웨어 또는 소프트웨어 장애가 발생하면 중요한 애플리케이션이 다시 시작됩니다. 클러스터에는 하드웨어 클러스터와 소프트웨어 클러스터의 두 가지 유형이 있습니다.

하드웨어 클러스터는 공유 디스크를 기반으로 하므로 서버와 공유 디스크 어레이 간의 연결에 종속성이 발생합니다.

SafeKit과 같은 소프트웨어 클러스터는 실시간 데이터 복제를 기반으로 하며 하드웨어에 구애받지 않습니다. 물리적 또는 가상 서버나 클라우드에 배포할 수 있습니다.

### 내결함성이란 무엇인가요? {#what-is-fault-tolerance}

내결함성 시스템은 특수 하드웨어 또는 특수 하이퍼바이저에 의존하여 하드웨어 오류를 감지하고 애플리케이션을 다시 시작하지 않고도 즉시 중복 하드웨어 구성 요소로 전환합니다.

내결함성 시스템은 하드웨어 오류만 처리하고 소프트웨어 오류는 처리하지 않는데, 소프트웨어 오류는 시스템 가동 중단의 가장 흔한 원인입니다.

## 고가용성 및 내결함성의 장단점 {#pros-and-cons-of-high-availability-and-fault-tolerance}

중요 애플리케이션을 장애로부터 보호하는 데에는 **소프트웨어 클러스터링**과 **내결함성 시스템**이라는 두 가지 주요 접근 방식이 있습니다. 각 접근 방식은 비용, 유연성, 복구 시간 및 하드웨어 요구 사항 측면에서 서로 다른 장단점을 제공합니다. 이러한 차이점을 이해하면 특정 요구 사항에 적합한 솔루션을 선택하는 데 도움이 됩니다.

**소프트웨어 클러스터링과 내결함성 시스템의 비교**

기준 | 소프트웨어 고가용성 클러스터 | 내결함성 시스템  
---|---|---  
제품 | [Windows 및 Linux용 SafeKit](</ko/>) | 내결함성 제품  
하드웨어/하이퍼바이저 | 전용 서버, 전용 하이퍼바이저가 필요 없습니다. 서버 및 PC용 Windows 커널에 포함된 표준 무료 하이퍼바이저인 Hyper-V와 함께 작동합니다. 메인라인 Linux 커널에 통합된 표준 무료 하이퍼바이저인 KVM (커널 기반 가상 머신)과 함께 작동합니다. 각 [서버는 여러 애플리케이션에 대해 다른 서버의 장애 조치 서버가 될 수 있습니다](</ko/architectures/active-active-cluster-real-time-replication/>). | 전용 하드웨어 또는 전용 하이퍼바이저. 보조 서버는 명령어 수준에서 동기화된 동일한 애플리케이션 실행 전용입니다.  
소프트웨어 오류 | 지원됨: 애플리케이션이 다른 서버의 다른 OS 환경에서 다시 시작됩니다. | 지원되지 않음: 동일한 소프트웨어 예외가 동일한 OS에서 두 서버에 동시에 발생합니다.  
애플리케이션 및 OS의 원활한 업그레이드/수정 | 예 — 애플리케이션 및 OS를 서버별로 원활하게 업그레이드/수정할 수 있습니다. N 및 N+1 버전이 공존할 수 있습니다. | 아니요. 두 서버 모두 동일한 애플리케이션과 OS 이미지를 사용합니다.  
RTO/RPO | SafeKit을 사용하면 복구 시간은 약 1분입니다. 이는 장애를 감지하고 애플리케이션을 다시 시작하는 데 걸리는 시간입니다. [RTO](</ko/best-practises/what-is-rpo-and-rto-with-examples/>)를 참조하십시오. SafeKit은 복제가 동기식이므로 데이터 손실이 없습니다. [RPO](</ko/best-practises/what-is-rpo-and-rto-with-examples/>)를 참조하십시오. | 내결함성 시스템의 복구 시간(RTO)은 0입니다. 장애 발생 시 애플리케이션이 다시 시작되지 않고 보조 서버에서 계속 실행됩니다. 데이터 손실(RPO)도 0입니다.  
유연성 | 표준 Windows 및 Linux OS가 설치된 모든 유형의 서버에서 실행할 수 있습니다 | 특정 하드웨어 또는 특정 하이퍼바이저에 따라 달라집니다  
적합한 대상 | [애플리케이션에 간단한 고가용성 옵션을 추가하려는 소프트웨어 공급업체](</ko/use-cases/application-clustering-software/>) | 하드웨어 장애가 주요 관심사인 환경  
  
**요약하자면**, SafeKit을 사용한 소프트웨어 고가용성은 표준 하드웨어에서 실행되고 롤링 업그레이드를 지원하며, 거의 제로에 가까운 다운타임(RTO ~1분)과 데이터 손실 제로를 제공하는 비용 효율적이고 유연한 솔루션입니다. 내결함성 시스템은 즉각적인 장애 조치(RTO = 0)를 제공하지만, 전용 하드웨어가 필요하고 독립적인 소프트웨어 업데이트를 위한 유연성이 부족합니다.

## FAQ: HA 클러스터와 내결함성 시스템 {#faq-ha-cluster-vs-fault-tolerant-server}

### 소프트웨어 HA 클러스터가 Stratus ftServer 또는 VMware vSphere Fault Tolerance를 대체할 수 있나요? {#can-a-software-ha-cluster-replace-a-fault-tolerant-server}

**주요 위험에 따라 다릅니다.** Stratus ftServer와 같은 내결함성 서버나 가상 머신용 VMware vSphere Fault Tolerance는 애플리케이션을 다시 시작하지 않고 하드웨어 또는 호스트 장애를 감추도록 설계되었습니다(RTO = 0). Stratus ztC Edge와 everRun에서는 가상 머신마다 다른 노드에서 재시작하는 고가용성 모드와 중단 없는 내결함성 모드 중에서 선택할 수 있습니다. SafeKit과 같은 소프트웨어 HA 클러스터는 약 1분 안에 두 번째 표준 서버에서 애플리케이션을 다시 시작하며, 동기식 복제 덕분에 데이터 손실이 없습니다. 또한 소프트웨어 장애에도 대응하고 서버를 한 대씩 업데이트할 수 있습니다.

Stratus, ftServer, ztC Edge 및 everRun는 각 소유자의 상표입니다. VMware 및 vSphere는 Broadcom Inc.의 상표입니다.


{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}