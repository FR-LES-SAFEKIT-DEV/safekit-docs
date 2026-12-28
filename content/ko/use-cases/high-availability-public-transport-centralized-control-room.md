---
title: "교통 관제실의 고가용성"
canonical: "https://safekit.eviden.com/ko/use-cases/high-availability-public-transport-centralized-control-room/"
description: "대중교통 관제실의 고가용성: RATP는 페일오버 기능이 있는 SafeKit 파리 메트로 1호선 무인 운행에 사용합니다."
category: "use-cases"
lang: "ko"
topics: "대중교통 통제실, 관제실이 왜 중요할까요?, 대중교통을 위한 SafeKit 고가용성, RATP의 실제 적용 사례"
hashpart: "public-transport-control-rooms, why-is-a-centralized-control-room-critical, safekit-high-availability-for-public-transport, real-world-implementation-at-ratp"
translation: "translate_md 2026-11-17.3 | glossaire 2026-11-17.30 | Translation LLM | 50 expressions"
translation_fm: "translate_md 2026-12-28.4 | glossary 2026-12-28.1 | 2026-12-28"
image: "/images/en/safekit-occ.jpg"
display_image: "/images/en/safekit-occ.webp"
image_alt: "OCC 시스템의 고가용성을 위한 두 대의 이중화 SafeKit 서버가 있는 지하철 운영 관제 센터"
primary_image: true
large_image_preview: true
socialImageWidth: 1200
socialImageHeight: 675
socialImageType: "image/jpeg"
twitterCard: "summary_large_image"
schemaType: "Article"
schemaMentions: ["RATP"]
---

# 교통 관제실의 고가용성 {#high-availability-for-transport-control-rooms}

<div class="hero">

<div class="hero-copy">

대중교통 관제실 고가용성: RATP는 무인 파리 지하철 1호선에 복제, 장애 조치, 부하 분산을 위해 SafeKit을 사용합니다.

</div>

![OCC 시스템의 고가용성을 위한 두 대의 이중화 SafeKit 서버가 있는 지하철 운영 관제 센터](/images/en/safekit-occ.webp)

</div>

## 대중교통 통제실 {#public-transport-control-rooms}

중앙 집중식 제어실은 현대 대중교통 시스템의 신경 중추입니다. 제어실은 전체 지하철 노선을 모니터링하고, 자동화된 운영을 관리하며, 승객의 안전을 보장합니다. 지하철 시스템, 자동화된 지하철 노선 및 버스 네트워크의 경우 제어실은 중단 없이 24시간 연중무휴로 운영되어야 합니다.

RATP는 파리 지하철을 관리합니다. 매일 1,000만 명 이상의 승객을 수송합니다. 파리 지하철 1호선은 완전 자동화되어 운전사가 없습니다. 이로 인해 관제실의 역할이 더욱 중요해졌습니다.

## 관제실이 왜 중요할까요? {#why-is-a-centralized-control-room-critical}

지하철 노선 운영자는 사소한 사건에도 즉시 대응해야 합니다. IT 시스템 장애가 발생하더라도 운영자가 노선 상황을 파악하는 데 지장이 있어서는 안 됩니다.

관제실 운영자의 주요 업무는 다음과 같습니다:

  * 선로 위 열차의 움직임 모니터링
  * 영상 카메라로 자동 감지된 사건 처리
  * 통신 시스템 및 공공 안내 관리
  * 안전 운영 및 승객 정보 감독

제어실의 시스템 장애는 승객 안전과 서비스 연속성에 직접적인 영향을 미칩니다. 제어실의 모든 중요 애플리케이션은 고가용성으로 보호되어야 합니다. 게이트웨이, 데이터베이스, 웹 프런트엔드 등이 그 예입니다.

## 대중교통을 위한 SafeKit 고가용성 {#safekit-high-availability-for-public-transport}

RATP는 1호선 자동화 프로젝트에서 다음과 같은 주요 제약에 직면했습니다:

  * 촉박한 배포 일정
  * 대부분의 애플리케이션은 원래 고가용성을 위해 설계되지 않았습니다
  * Windows 및 Linux 서버 모두에 대한 솔루션이 필요했습니다
  * SAN 스토리지나 네트워크 부하 분산 장치와 같은 고가의 하드웨어에 대한 예산은 없었습니다

SafeKit이 선택된 이유는 다음과 같습니다:

  * 공유 디스크나 SAN 없는 순수 소프트웨어 솔루션입니다
  * Windows와 Linux에서 동일한 솔루션을 제공합니다
  * 로드 밸런싱, 자동 장애 조치, 실시간 데이터 복제라는 세 가지 중요한 기능을 제공합니다
  * 표준 서버에 쉽게 구현할 수 있고, 관리하기 쉬우며, 다용도로 활용할 수 있습니다

## RATP의 실제 적용 사례 {#real-world-implementation-at-ratp}

RATP는 두 가지 유형의 클러스터에 SafeKit을 배포했습니다:

  * **Farm 클러스터**: 네트워크 부하 분산 및 자동 장애 조치가 포함된 액티브/액티브 클러스터
  * **Mirror 클러스터**: 실시간 데이터 복제 및 자동 장애 조치를 지원하는 액티브/패시브 클러스터

### 배포 방식 {#deployment-approach}

먼저 RATP는 기능적 요구사항을 정의했습니다. 그런 다음 각 보호 애플리케이션에 맞게 SafeKit을 구성했습니다. 애플리케이션 자체는 수정되지 않았습니다. SafeKit 서버에 물리적인 변경을 요구하지 않습니다.

SafeKit 애플리케이션 클러스터는 다음과 같습니다:

  * 동일한 운영 체제를 사용하는 두 대의 서버
  * 두 서버 모두에 설치된 애플리케이션
  * 두 서버 모두에 SafeKit 설치되었습니다
  * 고가용성 및 부하 분산을 위해 구성된 하나 이상의 애플리케이션 모듈

여러 애플리케이션 모듈을 동일한 클러스터에서 병렬로 실행할 수 있습니다. 이를 통해 서버 리소스 사용을 최적화할 수 있습니다. RATP는 테스트, 사전 프로덕션, 프로덕션의 세 단계에 걸쳐 SafeKit 모듈을 검증했습니다.

### 일일 운영 {#daily-operations}

이제 IT 운영자는 다음을 사용하여 모든 애플리케이션 클러스터를 관리합니다:

  * Windows 및 Linux에서 동일한 고가용성 솔루션
  * 모든 클러스터에 동일한 관리 콘솔을 사용합니다
  * 동일한 구성과 동일한 명령어
  * 로드 밸런싱, 고가용성 및 데이터 복제를 위한 통합 모니터링

중요 애플리케이션의 백업 서버는 별도의 기계실에 있습니다. 이 서버들은 별도의 전원 공급 장치로 작동합니다. 사고가 발생하더라도 파리 지하철 승객들은 서비스 중단 없이 계속 운행할 수 있습니다.

### 주요 이점 {#key-benefits}

  * **비용 절감**: 공유 디스크가 있는 고가의 SAN 인프라나 네트워크 부하 분산 장치가 필요 없습니다
  * **간소화된 관리**: 단일 콘솔로 Windows 및 Linux 클러스터 모두 관리
  * **고가용성**: 로드 밸런싱, 자동 장애 조치 및 실시간 데이터 복제
  * **프로젝트 영향 최소화**: 기존 애플리케이션은 수정할 필요가 없습니다
  * **운영 복원력**: 자동 복구를 통해 지속적인 승객 서비스 보장

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
