---
title: "항공 교통 관제 시스템의 고가용성"
canonical: "https://safekit.eviden.com/ko/use-cases/high-availability-air-traffic-control-system/"
description: "항공 교통 관제 시스템의 고가용성: ADB SafeGate 전 세계 공항에서 실시간 복제 및 장애 조치를 위해 SafeKit을 사용합니다."
category: "use-cases"
lang: "ko"
topics: "항공 교통 관제 시스템, 항공 교통 관제가 왜 중요할까요?, SafeKit이 항공 교통 관제 시스템을 보호하는 방법, ADB SafeGate의 실제 구현"
hashpart: "air-traffic-control-systems, why-is-air-traffic-control-critical, safekit-high-availability-for-atc, real-world-implementation-at-adb-safegate"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-17.22 | Translation LLM | 50 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-atc.jpg"
display_image: "/images/en/safekit-atc.webp"
image_alt: "ATC 시스템의 고가용성을 보장하는 두 대의 이중화 SafeKit 서버가 있는 항공 교통 관제탑"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "Article"
schemaMentions: ["ADB SafeGate"]
---

# 항공 교통 관제 시스템의 고가용성 {#high-availability-for-air-traffic-control-systems}

<div class="hero">

<div class="hero-copy">

항공 교통 관제 고가용성: ADB SafeGate는 전 세계 공항에서 Windows 기반 실시간 복제 및 자동 장애 조치에 SafeKit을 사용합니다.

</div>

![ATC 시스템의 고가용성을 보장하는 두 대의 이중화 SafeKit 서버가 있는 항공 교통 관제탑](/images/en/safekit-atc.webp)

</div>

## 항공 교통 관제 시스템 {#air-traffic-control-systems}

항공 교통 관제사는 상상할 수 있는 가장 복잡하고 스트레스가 많은 업무 중 하나를 수행합니다. 오늘날 영공은 혼잡하고 항공 교통은 매우 활발합니다. 항공기 유도에 단 한 번의 오류라도 발생하면 치명적인 결과를 초래할 수 있습니다. 현대의 항공 교통 관제 시스템은 정교한 소프트웨어 애플리케이션에 의존합니다. 이러한 애플리케이션은 관제사가 중요한 결정을 내리는 데 도움을 줍니다.

ADB SafeGate는 항공 교통 관제탑 소프트웨어를 포함한 에어사이드 솔루션을 전 세계에 제공하는 기업입니다. 이 솔루션은 175개국 이상 3,000개 이상의 공항에 적용되어 다음과 같은 중요한 공항 운영 데이터를 관리합니다:

  * 항공편 일정 및 항공 교통 흐름 정보
  * 기상 데이터
  * 비행장 조명 및 제어 상태
  * 에이프런 및 도킹 작업

## 항공 교통 관제가 왜 중요할까요? {#why-is-air-traffic-control-critical}

항공 교통 관제는 현존하는 가장 중요한 활동 중 하나입니다. 중요한 순간에 발생하는 모든 시스템 오류는 관제사의 의사 결정과 승객의 안전을 위협할 수 있습니다. 관제사는 자신을 지원하는 시스템에 대한 완전한 신뢰를 가져야 합니다.

하지만 서버, 운영 체제 또는 소프트웨어가 중요한 순간에 고장 나면 최고의 애플리케이션도 소용이 없습니다. ADB SafeGate는 중요한 환경의 가용성을 보장해야 할 필요성을 인식했습니다. 그리고 애플리케이션의 연중무휴 24시간 가동 시간을 보장하는 방법을 연구하기로 결정했습니다.

**과제**: 항공 교통 관제사를 위한 포괄적인 애플리케이션 제품군을 연중무휴 24시간 이용 가능하게 만드는 것입니다. 이는 항공 교통 관제에 필수적인 요구 사항입니다.

## SafeKit이 항공 교통 관제 시스템을 보호하는 방법 {#safekit-high-availability-for-atc}

ADB SafeGate는 Eviden의 소프트웨어 고가용성 솔루션인 SafeKit을 선택했습니다. 그 이유는 다음과 같습니다:

  * **연중무휴 24시간 이용 가능**: 중요 애플리케이션은 항상 사용 가능합니다
  * **이중화된 애플리케이션 서버**: 서버를 별도의 기계실에 배치하여 재해로부터 보호할 수 있습니다
  * **표준 서버**: 공유 디스크 및 복잡한 SAN 인프라 없음
  * **실시간 파일 복제**: 데이터 손실 없음(RPO = 0)
  * **자동 복구**: 장애 발생 후 수동 조치가 필요하지 않습니다

결과적으로 ADB SafeGate 소프트웨어를 사용하는 항공 교통 관제사는 복잡한 업무에 온전히 집중할 수 있습니다. 또한, 자신을 지원하는 시스템이 복원력이 뛰어나고 항상 사용 가능하다는 확신을 가질 수 있습니다.

## ADB SafeGate의 실제 구현 {#real-world-implementation-at-adb-safegate}

### 배포 방식 {#deployment-approach}

공항에서 ADB SafeGate는 두 대의 표준 Windows 서버에 애플리케이션과 SafeKit을 설치합니다. 서버에는 공유 디스크가 없습니다. 이 애플리케이션은 실시간 파일 복제 및 장애 발생 후 자동 복구의 이점을 누립니다.

### 실제 작동 방식 {#how-it-works-in-practice}

**1단계: 정상 작동**

애플리케이션은 SafeKit mirror 모듈 내의 서버 1에서만 실행됩니다. 클라이언트는 기본/보조 가상 IP 주소를 통해 서버 1에 자동으로 연결됩니다. 애플리케이션에서 수정된 파일만 복제됩니다. 이 파일들은 네트워크를 통해 실시간으로 서버 2로 전송됩니다. 이를 통해 네트워크 트래픽이 최소화됩니다.

서버 구성에 대한 전제 조건은 없습니다. 파일은 서버 1의 RAID5 디스크에 있거나 서버 2의 일반 디스크에 있을 수 있습니다.

쓰기는 두 서버 모두에 동기적으로 복제됩니다. 따라서 장애 발생 시 데이터가 손실되지 않습니다. 트랜잭션 애플리케이션에 의해 커밋된 데이터는 보조 서버에서 자동으로 사용할 수 있습니다. PostgreSQL이 그 예입니다. 이러한 보장은 비동기 복제로는 불가능합니다.

**2단계: 장애 발생 시 장애 조치**

서버 1에 장애가 발생하면 SafeKit은 자동으로 서버 2로 장애 조치합니다. 장애 조치 시간은 장애 감지 시간과 애플리케이션 재시작 시간을 더한 값과 같습니다. 기본 감지 시간 제한은 30초입니다. 디스크 복제 솔루션과 달리 파일 시스템 복구 지연이 없습니다.

**3단계: 장애 후 재동기화**

서버 1이 다시 시작되면 mirror 모듈이 파일을 자동으로 재동기화합니다.

서버 1의 다운타임 동안 서버 2에서 수정된 파일만 다시 동기화됩니다. 재동기화 중에도 애플리케이션은 서버 2에서 계속 실행됩니다. 재동기화 후 시스템은 다시 고가용성 및 보호 상태가 됩니다.

관리자는 애플리케이션이 서버 1에서 우선적으로 실행되기를 원할 수 있습니다. 이 경우, 서버 1로의 장애 복귀는 한 번의 클릭으로 수동으로 트리거할 수 있습니다. 자동화될 수도 있습니다.

### 공항의 주요 이점 {#key-benefits-for-airports}

  * **특별한 하드웨어가 필요 없습니다**. 표준 Windows 서버로 충분합니다
  * **공유 스토리지 없음**: 값비싼 SAN 인프라와 공유 디스크의 복잡성이 없습니다
  * **재해 복구**: 서버는 별도의 전원 공급 장치를 갖춘 별도의 기계실에 있을 수 있습니다
  * **데이터 손실 제로**: 동기 복제는 커밋된 모든 트랜잭션에 대해 RPO = 0을 보장합니다
  * **자동 복구**: 장애 발생 후 수동 조치가 필요하지 않습니다
  * **스트레스 감소**: 항공 교통 관제사는 중요한 결정을 지원하는 시스템을 신뢰할 수 있습니다
  * **글로벌 신뢰성**: 여러 국가 및 대륙의 공항에 성공적으로 구축되었습니다

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
