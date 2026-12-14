# AI 클린봇 작업 지침

기준일은 2026-12-14(KST)입니다. Codex는 코드 분석·복원·검증과 기술 문서 작성을 담당합니다. 일반 ChatGPT는 기술 학습·프로젝트 설명, 포트폴리오 기획, 취업 전략과 면접 준비를 지원합니다.

## 기준 원본과 작업 시작

1. 비공개 `wooimpact/ai-cleanbot`의 최신 `main` 커밋과 README, PROJECT_CONTEXT, PROJECT_STATUS, DECISIONS, CHANGELOG를 읽습니다. Drive는 복제·백업, 대화는 보충 근거입니다.
2. 로컬 체크아웃이 있으면 대상 원격·브랜치와 미커밋 변경을 확인하고 보존합니다. Drive 사본의 커밋과 내용 차이, 원본 자료의 권한과 사용자 승인 범위를 확인합니다.
3. 최신 main에서 목적별 브랜치를 사용합니다. main 직접 푸시와 임의 병합은 금지합니다. 쓰기 권한이 없으면 변경 제안을 별도 문서로 남깁니다.

## 기록과 공개 범위

- 원본과 검증된 복원본은 보존하고 개발본을 분리합니다. 삭제·이동·이름 변경이 필요한 원본은 먼저 목록과 계획을 제시합니다.
- 당시 구현, 연구 자료 설명, 현재 검증, 개인 기여, 팀 성과, LLM 지원 범위를 근거별로 구분합니다. 미확인 수치·발표·수상을 확정하지 않습니다.
- 원본 코드, 팀 자료, 데이터, 모델, 사진·영상 등의 외부 업로드와 패키지 설치·모델/데이터 다운로드·학습은 승인 범위를 확인합니다. 개인정보·비밀값 보호, 저장소 비공개, Drive 공유 설정 유지, 다른 프로젝트와 분리, 추가 비용 금지를 적용합니다.
- 반도체 테스트·검증 및 공장자동화 SW와의 관련성은 입력 검증, 재현, 임계값 및 평가를 직접 설명할 수 있는 범위에서 연결합니다.

## 종료와 Drive 동기화

실제 작업·검증 결과를 진행 상태와 변경 이력에 KST로 기록합니다. 허용된 커밋과 PR을 준비하고, 사용자 병합 후 GitHub main의 확정 커밋에서 관리 문서 전체를 읽어 Drive 프로젝트 문서에 복제합니다. 검토 브랜치 사본이 유용하면 별도로 명시하고 main 동기화와 구분합니다. Drive에서 직접 수정된 파일은 변경을 비교하고 보존하며 자동 덮어쓰지 않습니다. 업로드 후 파일명·상위 폴더·내용을 읽어 확인합니다. Drive의 SYNC_STATUS.md에 시각(KST), 저장소·브랜치·커밋, 대상, 성공·실패·미반영 사항을 기록합니다. 동기화 로그는 GitHub 커밋 대상에서 제외합니다. Drive 접근이 불가능하면 기존 커넥터나 승인된 무료 경로를 검토하고 제한을 보고합니다.

- [AI 클린봇 Drive](https://drive.google.com/drive/folders/1GXTusUaCk2EV_S75GYXobE8jAkxdI0Pi)
- [프로젝트 문서](https://drive.google.com/drive/folders/1CBRP_nTc1wPal7hDLs8ZgR9JUz1fYdXC) · [원본 자료](https://drive.google.com/drive/folders/1miBoruNZXzAnTF_2d-t3qHecPzQpqE6f) · [논문 및 발표자료](https://drive.google.com/drive/folders/11nBRqfepBsK1pr76FnQXm9oJk7nJBQSU) · [포트폴리오](https://drive.google.com/drive/folders/1y1t5MNCEg-rReyw7SYzAl45oVE5hm1eT)
