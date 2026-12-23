import pytest
from personalization import *

NEG, NEU = {"angry": 60.0, "sad": 20.0, "happy": 20.0}, {"neutral": 100.0}
G = dict(baseline_ms=1450, tolerance_ms=100, full_scale_ms=500)

# 1. 시선: 허용오차 경계
@pytest.mark.parametrize("dwell,expected", [
    (1450, 0), (1550, 0), (1350, 0),       # 평균, 허용오차 경계(±100ms)
    (1551, 0.2), (1349, 0.2),              # 경계를 1ms 넘음
    (2050, 100), (9000, 100)])             # 상한과 상한 초과
def test_gaze(dwell, expected):
    assert gaze_score(dwell, **G) == pytest.approx(expected)

# 2. 표정: 5회 평균과 얼굴 미검출
@pytest.mark.parametrize("caps,expected", [
    ([NEG]*5, 80), ([NEU]*5, 0), ([NEG]*3+[NEU]*2, 48), ([NEG]*3+[None]*2, 80)])
def test_expression(caps, expected):
    assert expression_score(caps) == pytest.approx(expected)

@pytest.mark.parametrize("caps", [[NEG]*2+[None]*3, [None]*5, [NEG]*4])
def test_expression_remeasure(caps):
    with pytest.raises(ValueError):
        expression_score(caps)

# 3. 가중합과 임계값 변환
@pytest.mark.parametrize("g,f,s,t", [
    (0, 0, 0, 1), (100, 100, 1, 0), (100, 0, .6, .4), (0, 100, .4, .6)])
def test_weight_and_threshold(g, f, s, t):
    assert sensitivity(g, f) == s
    assert threshold(s) == t

# 4. 판정: 확률이 임계값과 같으면 표시, 넘으면 가림
@pytest.mark.parametrize("p,s,hidden", [
    (.60, .93, True), (.60, .20, False),
    (.07, .93, False), (.0701, .93, True),
    (0, 1, False), (1, 0, False)])
def test_decision(p, s, hidden):
    assert bool(blinded_categories({"모욕": p}, {"모욕": s})) is hidden

def test_same_comment_two_users():
    probs = {"모욕": .60, "욕설": .30}
    assert blinded_categories(probs, {"모욕": .93, "욕설": .35}) == ["모욕"]
    assert blinded_categories(probs, {"모욕": .20, "욕설": .80}) == ["욕설"]

# 5. 이상 입력 차단
@pytest.mark.parametrize("call", [
    lambda: gaze_score(float("nan"), **G), lambda: gaze_score(-1, **G),
    lambda: sensitivity(101, 0), lambda: threshold(1.1),
    lambda: blinded_categories({"모욕": 1.2}, {"모욕": .5}),
    lambda: blinded_categories({"모욕": .5}, {})])
def test_invalid_input(call):
    with pytest.raises((ValueError, KeyError)):
        call()
