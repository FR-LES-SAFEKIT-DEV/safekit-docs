---
title: "동기식 vs. 비동기식 복제: 무엇을 선택할까?"
canonical: "https://safekit.eviden.com/ko/best-practises/synchronous-replication-vs-asynchronous-replication/"
description: "동기식 복제는 장애 조치 시 데이터 손실이 없지만, 비동기식 복제는 마지막 쓰기를 잃을 수 있습니다. 작동 방식, 반동기식 복제, 비교표."
category: "best-practises"
lang: "ko"
topics: "동기 또는 비동기 복제 시 애플리케이션 장애 조치로 인해 데이터가 손실될 수 있나요?, 목차, 비동기 복제는 어떻게 작동하나요?, 동기 복제는 어떻게 작동하나요?, 반동기 복제는 어떻게 작동하나요?, 최종 결론: 고가용성을 위한 올바른 복제 방식 선택, 비교표: 동기식 비동기식 반동기식, 비디오 가이드: 동기식 실시간 복제 및 고가용성 구성, 자주 묻는 질문: 고가용성 클러스터의 복제 전략"
hashpart: "data-loss-risk-synchronous-vs-asynchronous-failover, table-of-contents, how-asynchronous-replication-works, how-synchronous-replication-works, how-semi-synchronous-replication-works, best-practices-synchronous-vs-asynchronous-replication, comparison-synchronous-asynchronous-replication, videoguide-synchronous-real-time-replication-ha, faq-replication-high-availability"
translation: "translate_md 2026-11-20.8 | glossaire 2026-11-20.17 | Translation LLM | 52 expressions"
image: "/images/en/safekit-synchronous-vs-asynchronous-replication.jpg"
display_image: "/images/en/safekit-synchronous-vs-asynchronous-replication.webp"
image_alt: "데이터 손실이 없는 동기 복제와 두 서버 간 누락 데이터가 있는 비동기 복제 비교"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "TechArticle"
schemaFaq: [{"question": "SafeKit은 파일이 수정될 때마다 전체 파일을 네트워크로 전송하나요?", "answer": "**아니요.** SafeKit **바이트 수준 복제**를 사용합니다. 파일 내의 특정 I/O 수정을 가로채서 변경된 바이트만 복제하여 네트워크 트래픽을 최소화합니다."}, {"question": "애플리케이션이 파일에 쓸 때마다 복제가 트리거되나요?", "answer": "**아니요.** 복제는 애플리케이션이 로컬 디스크에 **I/O 커밋**을 요청할 때만 발생합니다. SafeKit은 쓰기를 완료하기 전에 보조 서버에서 이 데이터가 승인되었는지 확인합니다."}, {"question": "동기 복제는 애플리케이션 속도를 저하시키나요?", "answer": "지연 시간은 <strong>네트워크 왕복 시간(RTT)</strong>과 관련이 있습니다. LAN 에서는 그 영향이 미미합니다(NAS/SAN 스토리지와 유사). 지연 시간이 긴 WAN에서는 성능 병목 현상을 방지하기 위해 비동기 모드가 선호되는 경우가 많으며, 백업 솔루션(SafeKit 제외)이 필요합니다."}, {"question": "동기식 복제와 비동기식 복제 중 언제 선택해야 하나요?", "answer": "고가용성(자동 장애 조치, 데이터 손실 없음)을 위해 **동기식**을 선택하십시오. 거리가 멀어 실시간 동기화가 불가능하고 자동 장애 조치가 필요하지 않은 백업/DR의 경우 **비동기식**을 선택하십시오."}, {"question": "SafeKit은 비동기 복제를 지원하나요?", "answer": "**아니요.** SafeKit은 **자동 장애 조치**를 위해 데이터 손실이 없어야 하는 HA 솔루션입니다. 순수하게 비동기적인 요구 사항이 있는 경우 백업 솔루션을 찾아보십시오."}, {"question": "고가용성을 사용하면 백업 솔루션이 필요 없나요?", "answer": "**아니요, 고가용성이라고 해서 포괄적인 백업 솔루션이 필요 없는 것은 아닙니다.**\r\n\r\nSafeKit과 같은 실시간 복제 솔루션은 비즈니스 연속성을 보장합니다. 하지만 백업과는 다른 목적을 수행합니다. 실시간 복제는 하드웨어 장애 및 서버 다운타임으로부터 보호하도록 설계되었지만, 랜섬웨어와 같이 두 노드를 동시에 암호화하는 사이버 위협으로부터는 보호할 수 없습니다. 이러한 문제는 보존 정책이 있는 백업 솔루션만이 해결할 수 있습니다."}, {"question": "동기식 복제와 비동기식 복제를 어떻게 결합할 수 있나요?", "answer": "**3노드 하이브리드 아키텍처** 사용할 수 있습니다. HA를 위한 동기식 복제를 사용하는 2노드 로컬 클러스터와 재해 복구를 위한 비동기식 복제를 사용하는 백업 솔루션을 통한 세 번째 원격 복사본입니다.\r\n\r\n**자세한 내용**은 [SafeKit 고가용성 및 재해 복구(HADR)](</ko/best-practises/high-availability-disaster-recovery-hadr/>)를 참조하십시오"}, {"question": "SafeKit을 보완하는 백업 솔루션은 무엇입니까?", "answer": "**보존 정책에 따라 복원 지점을 유지하는 백업 및 복제 제품입니다**. 예를 들어 Veeam Backup & Replication, Commvault Cloud, Zerto가 있습니다. Veeam Backup & Replication은 백업과 비동기식 VM 복제본에 대해 구성 가능한 수의 복원 지점을 유지합니다. Commvault Cloud는 일수와 백업 주기를 기준으로 보존 규칙을 적용합니다. Zerto는 가상 머신을 비동기식으로 지속적으로 복제하며, 최대 30일의 저널 기록을 유지합니다. 이러한 제품은 삭제, 손상 또는 랜섬웨어 공격 이전 시점으로 데이터를 복구할 수 있지만, 마지막 복원 지점 이후에 기록된 데이터는 손실됩니다. SafeKit은 데이터 손실 없는 동기식 복제와 자동 장애 조치를 제공합니다. 두 방식은 서로 다른 위험으로부터 보호하므로 상호 보완적입니다. SafeKit은 서버 장애 후에도 데이터 손실 없이 애플리케이션을 계속 실행하지만, 삭제나 랜섬웨어에 의한 암호화도 두 번째 서버에 즉시 복제합니다. 반면 백업 솔루션은 자동 장애 조치를 수행하지 않고 가장 최근의 데이터를 잃지만, 흔히 원격 사이트에 보관된 사고 이전의 깨끗한 사본을 복원할 수 있습니다."}]
schemaMentions: [{"name": "Veeam Backup & Replication", "maker": "Veeam Software"}, {"name": "Commvault Cloud", "maker": "Commvault"}, {"name": "Zerto", "maker": "Hewlett Packard Enterprise"}]
---

# 동기식 vs. 비동기식 복제: 무엇을 선택할까? {#synchronous-vs-asynchronous-replication}

<div class="hero">

<div class="hero-copy">

동기 복제와 비동기 복제 비교: SafeKit 클러스터에서 동기 복제가 데이터 손실 제로(RPO 0)를 보장하는 이유와 비동기가 더 적합한 경우.

</div>

![데이터 손실이 없는 동기 복제와 두 서버 간 누락 데이터가 있는 비동기 복제 비교](/images/en/safekit-synchronous-vs-asynchronous-replication.webp)

</div>

![장애 조치 중 데이터 손실 위험을 보여주는 동기식 복제와 비동기식 복제의 비교 다이어그램](/images/ko/synchronous-asynchronous-replication-3-1024.svg "w:512")

## 동기 또는 비동기 복제 시 애플리케이션 장애 조치로 인해 데이터가 손실될 수 있나요? {#data-loss-risk-synchronous-vs-asynchronous-failover}

**동기 복제와 비동기 복제** 사이에는 상당한 차이가 있습니다. 선택에 따라 애플리케이션 장애 조치 중에 데이터 손실이 발생할 수 있습니다. 

  * SafeKit에서 구현하는 **동기 복제**는 <strong>고가용성(HA)</strong>에 필수적입니다. 이는 단 한 바이트도 손실 없이 트랜잭션 애플리케이션의 장애 조치를 보장합니다. 기본 서버의 디스크에 커밋된 모든 데이터는 보조 서버의 디스크에도 존재합니다.
  * **비동기 복제**는 일반적으로 <strong>백업 및 재해 복구(DR)</strong>에 사용됩니다. 비동기 복제를 사용하면 기본 서버의 디스크에 커밋된 데이터가 장애 발생 시 손실될 수 있습니다. 이 데이터는 아직 원격 사이트로 복사되지 않았습니다.
  * **반동기 복제**는 커밋된 데이터가 보조 서버에 도달하지만 반드시 디스크에 기록되지는 않는 대체 솔루션입니다.


이러한 솔루션들이 **상호 보완적이**라는 점을 이해하는 것이 중요합니다. SafeKit의 동기식 복제는 하드웨어 또는 소프트웨어 장애로부터 환경을 보호하고 연중무휴 24시간 가동 시간을 유지합니다. 백업 솔루션은 논리적 오류 및 랜섬웨어와 같은 사이버 위협으로부터 과거 데이터를 보호합니다. 예로는 Veeam Backup & Replication, Commvault Cloud, Zerto가 있으며, 이들은 비동기식 복제 또는 예약된 백업과 보존 정책을 사용하여 며칠 또는 몇 주 동안 복원 지점을 유지합니다.

사용자에게 가장 적합한 아키텍처를 선택하는 데 도움이 되도록 이 문서에서는 기술적 메커니즘과 애플리케이션 장애 조치에 미치는 영향을 설명합니다.




{{%  insert-safekit-4-buttons-ko  %}}
 

## 목차 {#table-of-contents}

  * [동기 또는 비동기 복제 시 애플리케이션 장애 조치로 인해 데이터가 손실될 수 있나요?](#data-loss-risk-synchronous-vs-asynchronous-failover)
  * [비동기 복제는 어떻게 작동하나요?](#how-asynchronous-replication-works)
  * [동기 복제는 어떻게 작동하나요?](#how-synchronous-replication-works)
  * [반동기 복제는 어떻게 작동하나요?](#how-semi-synchronous-replication-works)
  * [최종 결론: 고가용성을 위한 올바른 복제 방식 선택](#best-practices-synchronous-vs-asynchronous-replication)
  * [비교표: 동기식, 비동기식, 반동기식](#comparison-synchronous-asynchronous-replication)
  * [비디오 가이드: 동기식 실시간 복제 및 고가용성 구성](#videoguide-synchronous-real-time-replication-ha)
  * [자주 묻는 질문: 고가용성 클러스터의 복제 전략](#faq-replication-high-availability)
  * [SafeKit 고가용성 내비게이션 허브](#hub)


## 비동기 복제는 어떻게 작동하나요? {#how-asynchronous-replication-works}

**비동기 복제**에서 기본 서버 쓰기 작업을 즉시 승인하고, 나중에 **지연된 예약된 일괄 처리**로 복제본을 업데이트합니다. 이러한 분리는 **장거리 복제**의 지연 시간 문제를 극복하여 원격 사이트 전반의 **백업 및 재해 복구**를 위한 선호되는 전략이 됩니다.

하지만 이러한 효율성은 **일관성**이라는 문제를 야기하는데, 보조 서버가 오래된 정보를 보유할 수 있기 때문입니다. 보조 업데이트는 기본 쓰기가 완료된 후에 발생하므로, 기본 서버에 장애가 발생하면 **전송 중인 데이터가** 손실됩니다.

## 동기 복제는 어떻게 작동하나요? {#how-synchronous-replication-works}

SafeKit에서 구현된 **동기 복제**를 사용하면 기본 서버에서 애플리케이션 또는 파일 시스템 캐시에 의해 디스크 I/O 작업이 수행될 때 시스템은 이중 승인 프로세스를 통해 데이터 일관성을 보장합니다.

SafeKit은 최종 승인을 애플리케이션 또는 파일 시스템 캐시로 다시 보내기 전에 로컬 디스크와 보조 서버 모두로부터 **I/O 승인**을 기다립니다. 이 동기식 메커니즘은 **트랜잭션 애플리케이션의 장애 조치**에 필수적이며, 트랜잭션이 커밋된 것으로 간주되기 전에 두 노드 모두에서 완전히 보호되도록 보장합니다.

## 반동기 복제는 어떻게 작동하나요? {#how-semi-synchronous-replication-works}

**반동기 복제**는 데이터 무결성을 위한 하이브리드 접근 방식입니다. 동기 복제와 마찬가지로 SafeKit 주 서버와 보조 서버 모두로부터 확인을 받은 후에야 애플리케이션 또는 파일 시스템 캐시에 I/O 작업을 확인합니다.

가장 큰 차이점은 **보조 서버의 응답 시점**에 있습니다. 반동기식의 경우, 보조 서버는 **메모리에서 데이터를 수신하**는 즉시 기본 서버에 확인 응답을 보내고, 그 후에 디스크에 커밋합니다. 반면, **동기식 복제**는 보조 서버가 확인 응답을 보내기 전에 I/O를 물리적 디스크에 기록해야 합니다.

## 최종 결론: 고가용성을 위한 올바른 복제 방식 선택 {#best-practices-synchronous-vs-asynchronous-replication}

**동기식 복제와 비동기식 복제** 중 어떤 것을 선택할지는 절대적인 데이터 무결성과 네트워크 성능 사이의 절충 문제입니다. 미션 크리티컬 인프라의 경우, 이 결정은 <strong>복구 지점 목표(RPO)</strong>를 직접적으로 결정합니다.

**요약:**

  * **비동기 복제:** **백업**을 위한 표준이지만 **고가용성**을 위한 표준은 아닙니다. 장거리 연결을 지원합니다. 그러나 보조 노드 데이터가 기본 노드 데이터보다 뒤처지기 때문에 데이터 손실의 내재적 위험이 있습니다.
  * **동기 복제:** **고가용성**을 위한 표준이지만 **백업용**은 아닙니다. 보조 노드 파일이 기본 노드의 실시간 복제본이 되도록 하여 **데이터 손실 없는 장애 조치**를 보장합니다. 
  * **반동기 복제:** **고가용성**을 위한 고성능 중간 지점을 제공합니다. 디스크 쓰기 전에 메모리 수준에서 데이터를 확인하여 비동기 방식에 비해 우수한 데이터 보호를 유지하면서 지연 시간을 최소화합니다. 


**⭐ SafeKit 권장 사항:** 중요한 애플리케이션의 경우, 항상 **동기식 또는 반동기식 복제**를 우선적으로 사용하여 비즈니스 연속성을 보장하고 성능을 극대화하며 일관성 없는 장애 조치와 관련된 위험을 제거하십시오.

## 비교표: 동기식, 비동기식, 반동기식 {#comparison-synchronous-asynchronous-replication}

특징 | 동기식 | 반동기식 | 비동기  
---|---|---|---  
RPO (잠재적 데이터 손실) | 0 | 0 | 0이 아님(데이터 손실: 마지막 비동기 복사에 따라 달라짐)  
원격 I/O 확인 | 원격 디스크 쓰기 후 | 원격 RAM 쓰기 후 | 확인 응답을 기다리지 않습니다  
성능 영향 | 낮은 지연 시간의 네트워크 필요 - 왕복 시간(일반적으로 RTT &lt; 5ms)에 따라 달라짐 | 낮은 지연 시간의 네트워크 필요 - 왕복 시간(일반적으로 RTT &lt; 5ms)에 따라 달라짐 | 높은 지연 시간의 네트워크를 지원합니다  
거리 제한 | 로컬/확장 VLAN | 로컬/확장 VLAN | 광역 통신망(WAN)  
추천 대상 | 고가용성(자동 장애 조치) | 고가용성(자동 장애 조치) | 백업 솔루션(수동 장애 조치)  
  
## 비디오 가이드: 동기식 실시간 복제 및 고가용성 구성 {#videoguide-synchronous-real-time-replication-ha}


{{%  insert-safekit-mirror-video-ko  %}}
 

## 자주 묻는 질문: 고가용성 클러스터의 복제 전략 {#faq-replication-high-availability}

### 복제 기술 및 메커니즘 {#replication-technology--mechanics}

#### SafeKit은 파일이 수정될 때마다 전체 파일을 네트워크로 전송하나요? {#safekit-byte-level-replication-vs-full-file-transfer}

**아니요.** SafeKit **바이트 수준 복제**를 사용합니다. 파일 내의 특정 I/O 수정을 가로채서 변경된 바이트만 복제하여 네트워크 트래픽을 최소화합니다.

#### 애플리케이션이 파일에 쓸 때마다 복제가 트리거되나요? {#safekit-synchronous-replication-timing}

**아니요.** 복제는 애플리케이션이 로컬 디스크에 **I/O 커밋**을 요청할 때만 발생합니다. SafeKit은 쓰기를 완료하기 전에 보조 서버에서 이 데이터가 승인되었는지 확인합니다.

#### 동기 복제는 애플리케이션 속도를 저하시키나요? {#synchronous-replication-performance-impact}

지연 시간은 <strong>네트워크 왕복 시간(RTT)</strong>과 관련이 있습니다. LAN 에서는 그 영향이 미미합니다(NAS/SAN 스토리지와 유사). 지연 시간이 긴 WAN에서는 성능 병목 현상을 방지하기 위해 비동기 모드가 선호되는 경우가 많으며, 백업 솔루션(SafeKit 제외)이 필요합니다.

* * *

### 배포 전략: HA 대 백업 {#deployment-strategy-ha-vs-backup}

#### 동기식 복제와 비동기식 복제 중 언제 선택해야 하나요? {#choosing-sync-vs-async}

고가용성(자동 장애 조치, 데이터 손실 없음)을 위해 **동기식**을 선택하십시오. 거리가 멀어 실시간 동기화가 불가능하고 자동 장애 조치가 필요하지 않은 백업/DR의 경우 **비동기식**을 선택하십시오.

#### SafeKit은 비동기 복제를 지원하나요? {#safekit-support-asynchronous}

**아니요.** SafeKit은 **자동 장애 조치**를 위해 데이터 손실이 없어야 하는 HA 솔루션입니다. 순수하게 비동기적인 요구 사항이 있는 경우 백업 솔루션을 찾아보십시오.

#### 고가용성을 사용하면 백업 솔루션이 필요 없나요? {#high-availability-vs-backup}

**아니요, 고가용성이라고 해서 포괄적인 백업 솔루션이 필요 없는 것은 아닙니다.**

SafeKit과 같은 실시간 복제 솔루션은 비즈니스 연속성을 보장합니다. 하지만 백업과는 다른 목적을 수행합니다. 실시간 복제는 하드웨어 장애 및 서버 다운타임으로부터 보호하도록 설계되었지만, 랜섬웨어와 같이 두 노드를 동시에 암호화하는 사이버 위협으로부터는 보호할 수 없습니다. 이러한 문제는 보존 정책이 있는 백업 솔루션만이 해결할 수 있습니다.

#### SafeKit을 보완하는 백업 솔루션은 무엇입니까? {#which-backup-solutions-complement-safekit}

**보존 정책에 따라 복원 지점을 유지하는 백업 및 복제 제품입니다**. 예를 들어 Veeam Backup & Replication, Commvault Cloud, Zerto가 있습니다. Veeam Backup & Replication은 백업과 비동기식 VM 복제본에 대해 구성 가능한 수의 복원 지점을 유지합니다. Commvault Cloud는 일수와 백업 주기를 기준으로 보존 규칙을 적용합니다. Zerto는 가상 머신을 비동기식으로 지속적으로 복제하며, 최대 30일의 저널 기록을 유지합니다. 이러한 제품은 삭제, 손상 또는 랜섬웨어 공격 이전 시점으로 데이터를 복구할 수 있지만, 마지막 복원 지점 이후에 기록된 데이터는 손실됩니다. SafeKit은 데이터 손실 없는 동기식 복제와 자동 장애 조치를 제공합니다. 두 방식은 서로 다른 위험으로부터 보호하므로 상호 보완적입니다. SafeKit은 서버 장애 후에도 데이터 손실 없이 애플리케이션을 계속 실행하지만, 삭제나 랜섬웨어에 의한 암호화도 두 번째 서버에 즉시 복제합니다. 반면 백업 솔루션은 자동 장애 조치를 수행하지 않고 가장 최근의 데이터를 잃지만, 흔히 원격 사이트에 보관된 사고 이전의 깨끗한 사본을 복원할 수 있습니다.

**자세한 내용**은 [SafeKit 고가용성 및 재해 복구(HADR)](</ko/best-practises/high-availability-disaster-recovery-hadr/>)를 참조하십시오

Veeam은 Veeam Software의 상표입니다. Commvault 및 Commvault Cloud는 Commvault Systems, Inc.의 상표입니다. Zerto는 Hewlett Packard Enterprise의 상표입니다.

#### 동기식 복제와 비동기식 복제를 어떻게 결합할 수 있나요? {#combining-synchronous-asynchronous-replication}

**3노드 하이브리드 아키텍처** 사용할 수 있습니다. HA를 위한 동기식 복제를 사용하는 2노드 로컬 클러스터와 재해 복구를 위한 비동기식 복제를 사용하는 백업 솔루션을 통한 세 번째 원격 복사본입니다.

**자세한 내용**은 [SafeKit 고가용성 및 재해 복구(HADR)](</ko/best-practises/high-availability-disaster-recovery-hadr/>)를 참조하십시오


{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}