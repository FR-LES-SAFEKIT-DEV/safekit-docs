---
title: "SafeKit checker: 장애 감지 및 재시작"
canonical: "https://safekit.eviden.com/ko/training/safekit-checkers/"
description: "mirror 모듈과 farm 모듈 모두에 적용되는 SafeKit checker와 재시작 checker를 설명합니다."
category: "training"
lang: "ko"
topics: "동영상 시청, 개요, 학습 내용, 동영상 챕터, 자료 다운로드, 관련 페이지"
hashpart: "watch-the-video, overview, what-you-will-learn, chapters, download, related"
image: "https://i.ytimg.com/vi/Ru-YyPmIQa0/maxresdefault.jpg"
image_alt: "SafeKit checker: 장애 감지 및 재시작"
schemaType: "TechArticle"
trainingui:
  duration: "재생 시간"
  language: "언어"
  subtitles: "자막"
  video_language: "영어"
  part_of: "이 동영상은 SafeKit 무료 온라인 교육 및 인증 과정에 포함되어 있습니다"
  part_of_link: "SafeKit 무료 온라인 교육 및 인증"
videos:
  - id: "Ru-YyPmIQa0"
    name: "SafeKit Checker"
    description: "mirror 모듈과 farm 모듈 모두에 적용되는 SafeKit checker와 재시작 checker를 설명합니다."
    uploadDate: "2026-03-01T00:00:00+01:00"
    duration: 1234
    language: "en"
    thumbnail: "maxresdefault"
    chapters:
      - name: "개요"
        start: 0
      - name: "프로세스 및 서비스 모니터링 checker (<errd>)"
        start: 248
      - name: "네트워크 인터페이스 및 가상 IP checker (<intf> 및 <ip>)"
        start: 418
      - name: "사용자 스크립트 기반 사용자 정의 checker (<custom>)"
        start: 491
      - name: "네트워크 격리 시 split brain checker (<splitbrain>)"
        start: 638
      - name: "<tcp>, <ping>, <module> checker"
        start: 774
      - name: "checker에 따른 모듈 상태 전환"
        start: 998
---

# SafeKit checker: 장애 감지 및 재시작 {#safekit-checkers}

mirror 모듈과 farm 모듈 모두에 적용되는 SafeKit checker와 재시작 checker를 설명합니다.

## 동영상 시청 {#watch-the-video}

{{< safekit-video >}}

## 개요 {#overview}

mirror 모듈과 farm 모듈 모두에 적용되는 SafeKit checker와 재시작 checker를 설명합니다.

checker는 장애를 감지하고 재시작 또는 failover 여부를 결정하는 모듈의 구성 요소입니다. 이 동영상에서는 프로세스와 서비스용 errd checker, 인터페이스 및 가상 IP 주소 checker, 사용자 스크립트 기반의 사용자 정의 checker, 네트워크 격리 시 사용하는 split brain checker, tcp, ping, module checker, 그리고 checker에 따라 모듈 상태가 변경되는 방식을 소개합니다.

동영상은 7개의 챕터로 구성되어 있습니다: 개요, 프로세스 및 서비스 모니터링 checker (&lt;errd&gt;), 네트워크 인터페이스 및 가상 IP checker (&lt;intf&gt; 및 &lt;ip&gt;), 사용자 스크립트 기반 사용자 정의 checker (&lt;custom&gt;), 네트워크 격리 시 split brain checker (&lt;splitbrain&gt;), &lt;tcp&gt;, &lt;ping&gt;, &lt;module&gt; checker, checker에 따른 모듈 상태 전환.

동영상 길이는 20:34이며 영어로 제공됩니다. 동영상에 사용된 PowerPoint 슬라이드는 아래에서 다운로드할 수 있습니다. 더 알아보려면 이 페이지 하단의 관련 페이지를 참고하거나 SafeKit 교육 플랫폼에서 무료 퀴즈를 풀어 보십시오.

## 학습 내용 {#what-you-will-learn}

- errd checker로 프로세스와 서비스를 모니터링하는 방법
- 네트워크 인터페이스와 가상 IP 주소를 점검하는 방법
- 사용자 정의 checker를 작성하고 split brain checker를 사용하는 방법
- checker에 따라 모듈 상태가 변경되는 방식

## 동영상 챕터 {#chapters}

챕터를 클릭하면 YouTube에서 해당 시점부터 동영상이 열립니다.

{{< safekit-video-chapters >}}

## 자료 다운로드 {#download}

- [PowerPoint 슬라이드 (pptx)](<https://github.com/FR-LES-SAFEKIT-DEV/safekit-training/releases/download/v1.0/8-checkers-en.pptx>)
- [퀴즈와 무료 인증을 제공하는 SafeKit 교육 플랫폼](<https://training.my.evidian.com/>)

## 관련 페이지 {#related}

- [클러스터의 하트비트, 장애 조치 및 쿼럼](/ko/best-practises/heartbeat-failover-quorum-windows-linux-cluster/)
- [클러스터의 정전 및 네트워크 격리](/ko/best-practises/power-outage-and-network-isolation-in-a-cluster/)
- [SafeKit 교육 동영상 전체 보기](/ko/training/)

{{%  insert-safekit-hub-ko  %}}

{{%  insert-safekit-4-buttons-ko  %}}
