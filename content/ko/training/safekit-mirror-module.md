---
title: "SafeKit mirror 모듈: userconfig.xml 및 스크립트"
canonical: "https://safekit.eviden.com/ko/training/safekit-mirror-module/"
description: "SafeKit mirror 모듈 상세 설명: 재시작 스크립트, userconfig.xml의 내부 파라미터, 운영."
category: "training"
lang: "ko"
topics: "동영상 시청, 개요, 학습 내용, 동영상 챕터, 자료 다운로드, 관련 페이지"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/SmWwVUYsx9Q/maxresdefault.jpg"
image_alt: "SafeKit mirror 모듈: userconfig.xml 및 스크립트"
schemaType: "TechArticle"
trainingui:
  duration: "재생 시간"
  language: "언어"
  subtitles: "자막"
  video_language: "영어"
  part_of: "이 동영상은 SafeKit 무료 온라인 교육 및 인증 과정에 포함되어 있습니다"
  part_of_link: "SafeKit 무료 온라인 교육 및 인증"
videos:
  - id: "SmWwVUYsx9Q"
    name: "SafeKit Mirror 모듈"
    description: "SafeKit mirror 모듈 상세 설명: 재시작 스크립트, userconfig.xml의 내부 파라미터, 운영."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1614
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "개요"
        start: 0
      - name: "userconfig.xml 개요"
        start: 179
      - name: "Heartbeat (<hearbeat>)"
        start: 217
      - name: "가상 IP 주소 (<vip>)"
        start: 292
      - name: "실시간 파일 복제 (<rfs>)"
        start: 583
      - name: "실시간 파일 복제는 어떻게 동작합니까?"
        start: 738
      - name: "start_prim / stop_prim 스크립트"
        start: 965
      - name: "Mirror 상태 전환"
        start: 1146
---

# SafeKit mirror 모듈: userconfig.xml 및 스크립트 {#safekit-mirror-module}

SafeKit mirror 모듈 상세 설명: 재시작 스크립트, userconfig.xml의 내부 파라미터, 운영.

## 동영상 시청 {#watch-the-video}

{{< safekit-video >}}

## 개요 {#overview}

SafeKit mirror 모듈 상세 설명: 재시작 스크립트, userconfig.xml의 내부 파라미터, 운영.

자체 모듈을 구성하는 사용자를 위한 심층 설명입니다. mirror 모듈의 userconfig.xml 파일을 따라가며 heartbeat, 가상 IP 주소, 실시간 파일 복제와 그 동작 방식을 살펴본 다음 start_prim 및 stop_prim 재시작 스크립트와 mirror 상태 전환을 설명합니다. 웹 콘솔에 대한 기본 지식이 있으면 좋습니다.

동영상은 8개의 챕터로 구성되어 있습니다: 개요, userconfig.xml 개요, Heartbeat (&lt;hearbeat&gt;), 가상 IP 주소 (&lt;vip&gt;), 실시간 파일 복제 (&lt;rfs&gt;), 실시간 파일 복제는 어떻게 동작합니까?, start_prim / stop_prim 스크립트, Mirror 상태 전환.

동영상 길이는 26:54이며 영어로 제공됩니다. 동영상에 사용된 PowerPoint 슬라이드는 아래에서 다운로드할 수 있습니다. 더 알아보려면 이 페이지 하단의 관련 페이지를 참고하거나 SafeKit 교육 플랫폼에서 무료 퀴즈를 풀어 보십시오.

## 학습 내용 {#what-you-will-learn}

- mirror 모듈용 userconfig.xml의 구조
- heartbeat, 가상 IP 주소, 실시간 파일 복제를 구성하는 방법
- start_prim 및 stop_prim 스크립트의 동작 방식
- mirror 상태 전환

## 동영상 챕터 {#chapters}

챕터를 클릭하면 YouTube에서 해당 시점부터 동영상이 열립니다.

{{< safekit-video-chapters >}}

## 자료 다운로드 {#download}

- [PowerPoint 슬라이드 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/6-mirror-module-en.pptx>)
- [퀴즈와 무료 인증을 제공하는 SafeKit 교육 플랫폼](<https://training.my.evidian.com/>)

## 관련 페이지 {#related}

- [SafeKit mirror 클러스터: 실시간 복제 및 장애 조치](/ko/architectures/file-replication-byte-level-with-failover-mirror-cluster/)
- [클러스터의 가상 IP 주소 작동 방식은?](/ko/best-practises/how-a-virtual-ip-address-works/)
- [SafeKit mirror 클러스터의 가상 IP 주소 테스트](/ko/best-practises/test-primary-backup-vip-mirror/)
- [SafeKit 교육 동영상 전체 보기](/ko/training/)

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
