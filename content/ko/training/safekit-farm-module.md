---
title: "SafeKit farm 모듈: 네트워크 로드 밸런싱과 failover"
canonical: "https://safekit.eviden.com/ko/training/safekit-farm-module/"
description: "SafeKit farm 모듈 상세 설명: 네트워크 로드 밸런싱, failover, 재시작 스크립트, 내부 파라미터."
category: "training"
lang: "ko"
topics: "동영상 시청, 개요, 학습 내용, 동영상 챕터, 자료 다운로드, 관련 페이지"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/tFYXIa_KRHc/maxresdefault.jpg"
image_alt: "SafeKit farm 모듈: 네트워크 로드 밸런싱과 failover"
schemaType: "TechArticle"
trainingui:
  duration: "재생 시간"
  language: "언어"
  subtitles: "자막"
  video_language: "영어"
  part_of: "이 동영상은 SafeKit 무료 온라인 교육 및 인증 과정에 포함되어 있습니다"
  part_of_link: "SafeKit 무료 온라인 교육 및 인증"
videos:
  - id: "tFYXIa_KRHc"
    name: "SafeKit Farm 모듈 - 네트워크 로드 밸런싱과 failover"
    description: "SafeKit farm 모듈 상세 설명: 네트워크 로드 밸런싱, failover, 재시작 스크립트, 내부 파라미터."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 977
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "개요"
        start: 0
      - name: "userconfig.xml 개요"
        start: 125
      - name: "Farm heartbeat (<farm>)"
        start: 161
      - name: "가상 IP 주소 및 로드 밸런싱 규칙 (<vip>)"
        start: 195
      - name: "start_both / stop_both 스크립트"
        start: 558
      - name: "Farm 상태 전환"
        start: 715
---

# SafeKit farm 모듈: 네트워크 로드 밸런싱과 failover {#safekit-farm-module}

SafeKit farm 모듈 상세 설명: 네트워크 로드 밸런싱, failover, 재시작 스크립트, 내부 파라미터.

## 동영상 시청 {#watch-the-video}

{{< safekit-video >}}

## 개요 {#overview}

SafeKit farm 모듈 상세 설명: 네트워크 로드 밸런싱, failover, 재시작 스크립트, 내부 파라미터.

자체 farm 모듈을 구성하는 사용자를 위한 심층 설명입니다. farm 모듈의 userconfig.xml 파일을 따라가며 farm heartbeat, 가상 IP 주소, 로드 밸런싱 규칙을 살펴본 다음 start_both 및 stop_both 재시작 스크립트와 farm 상태 전환을 설명합니다. 웹 콘솔에 대한 기본 지식이 있으면 좋습니다.

동영상은 6개의 챕터로 구성되어 있습니다: 개요, userconfig.xml 개요, Farm heartbeat (&lt;farm&gt;), 가상 IP 주소 및 로드 밸런싱 규칙 (&lt;vip&gt;), start_both / stop_both 스크립트, Farm 상태 전환.

동영상 길이는 16:17이며 영어로 제공됩니다. 동영상에 사용된 PowerPoint 슬라이드는 아래에서 다운로드할 수 있습니다. 더 알아보려면 이 페이지 하단의 관련 페이지를 참고하거나 SafeKit 교육 플랫폼에서 무료 퀴즈를 풀어 보십시오.

## 학습 내용 {#what-you-will-learn}

- farm 모듈용 userconfig.xml의 구조
- farm heartbeat를 구성하는 방법
- 가상 IP 주소와 로드 밸런싱 규칙을 구성하는 방법
- farm 상태 전환

## 동영상 챕터 {#chapters}

챕터를 클릭하면 YouTube에서 해당 시점부터 동영상이 열립니다.

{{< safekit-video-chapters >}}

## 자료 다운로드 {#download}

- [PowerPoint 슬라이드 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/7-farm-module-en.pptx>)
- [퀴즈와 무료 인증을 제공하는 SafeKit 교육 플랫폼](<https://training.my.evidian.com/>)

## 관련 페이지 {#related}

- [SafeKit farm 클러스터: 네트워크 부하 분산 및 장애 조치](/ko/architectures/network-load-balancing-cluster/)
- [클러스터의 가상 IP 주소 작동 방식은?](/ko/best-practises/how-a-virtual-ip-address-works/)
- [SafeKit farm 클러스터의 가상 IP 주소 테스트](/ko/best-practises/test-load-balancing-vip-farm/)
- [SafeKit 교육 동영상 전체 보기](/ko/training/)

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
