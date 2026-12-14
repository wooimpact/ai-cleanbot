# 프로젝트 배경과 기술 구조

한양대학교 ERICA 코드마스터 팀 캡스톤의 목표는 사용자에 따라 다른 불쾌 반응을 반영해 웹 유해 표현을 필터링하는 것입니다. 학술논문 제목은 「감정 분석을 활용한 개인 맞춤형 AI 클린봇」(A Sentiment Analysis-Driven Personalized AI Cleaning Bot)입니다.

| 근거 | 확인 사항 |
| --- | --- |
| 초기 캡스톤 보고서 | 시선·표정 반응, 사용자 확인과 데이터 관리, EXE 통합은 설계·계획으로 기록됩니다. |
| 논문·발표 | OpenCV·dlib, DeepFace, 시선·표정 기반 민감도, KcELECTRA 및 TamperMonkey 필터링을 기술합니다. 정적 감정 분석·블라인드 화면이 있습니다. |
| 확보 코드 | KoELECTRA 기반 11개 다중 라벨, 가중 Focal Loss, WeightedRandomSampler, 검증 F1 기반 범주별 임계값과 테스트 평가를 확인했습니다. |
| 남은 근거 | 최종 실행 모델, 사용자별 민감도와 코드의 임계값 연결, 비전·브라우저 연동 코드, 독립 시연 영상, 정량 성능, 학회·수상 공식 확인 자료가 부족합니다. |

보존 위치는 Codex 작업 공간의 `/workspace/AI_CleanBot/original`, `references`, `restored`와 `/workspace/AI_CleanBot_Original.zip`입니다. 분석 문서는 `documentation`, 후속 실험 코드는 `development`에 있습니다. 보존 ZIP은 별도 추출과 파일 해시 검증을 마쳤습니다. 원본·연구자료 Drive 폴더는 승인된 자료의 보관 위치입니다.
