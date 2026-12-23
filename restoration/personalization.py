"""개인 민감도 점수 계산과 댓글 가림 판정 (2026년 재구현).

2025년 캡스톤 원본 코드는 남아 있지 않아 최종 발표자료의 설계를 기준으로 다시 작성했다.
- 발표자료 근거: 시선 60% + 표정 40%, 0~100점, 민감할수록 낮아지는 임계값
- 재구현하며 정한 값: 편차를 0~100점으로 바꾸는 직선 변환(full_scale_ms), 최소 유효 촬영 3회
"""
from math import isfinite

GAZE_WEIGHT, FACE_WEIGHT = 0.6, 0.4
CAPTURES = 5        # 문장당 표정 촬영 횟수
MIN_VALID = 3       # 이보다 적게 검출되면 재측정
NEGATIVE = ("angry", "disgust", "fear", "sad")


def _check(value, low, high, name):
    if not isfinite(value) or not low <= value <= high:
        raise ValueError(f"{name}은(는) {low}~{high} 범위여야 합니다: {value}")
    return value


def gaze_score(dwell_ms, baseline_ms, tolerance_ms, full_scale_ms):
    """응시시간이 개인 평균에서 허용오차를 넘게 벗어난 정도를 0~100점으로 바꾼다."""
    for name, v in (("응시시간", dwell_ms), ("개인 평균", baseline_ms), ("허용오차", tolerance_ms)):
        _check(v, 0, float("1e9"), name)
    if not isfinite(full_scale_ms) or full_scale_ms <= 0:
        raise ValueError("full_scale_ms는 0보다 커야 합니다")
    excess = abs(dwell_ms - baseline_ms) - tolerance_ms
    return min(max(excess / full_scale_ms * 100, 0.0), 100.0)


def expression_score(captures):
    """5회 촬영의 부정 감정 점수 평균(0~100). 얼굴 미검출 촬영은 None으로 받는다."""
    if len(captures) != CAPTURES:
        raise ValueError(f"표정 촬영은 {CAPTURES}회여야 합니다")
    valid = [min(sum(c.get(k, 0.0) for k in NEGATIVE), 100.0) for c in captures if c is not None]
    if len(valid) < MIN_VALID:
        raise ValueError("얼굴 검출이 부족해 재측정이 필요합니다")
    return sum(valid) / len(valid)


def sensitivity(gaze, face):
    """개인 민감도 점수(0~1). 클수록 해당 주제에 민감하다."""
    _check(gaze, 0, 100, "시선 점수")
    _check(face, 0, 100, "표정 점수")
    return round((GAZE_WEIGHT * gaze + FACE_WEIGHT * face) / 100, 6)


def threshold(sens):
    """필터링 임계값(1~0). 부동소수점 오차로 경계 판정이 바뀌지 않도록 반올림한다."""
    return round(1 - _check(sens, 0, 1, "개인 민감도 점수"), 6)


def blinded_categories(probs, profile):
    """예측 확률이 개인 임계값을 넘은 범주 목록. 비어 있으면 댓글을 그대로 표시한다."""
    missing = set(probs) - set(profile)
    if missing:
        raise KeyError(f"개인 민감도가 없는 범주: {sorted(missing)}")
    return [c for c, p in probs.items() if _check(p, 0, 1, "예측 확률") > threshold(profile[c])]
