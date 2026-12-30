from Question import Question
from question_bank import q_b
from session import Session

def test_Question():
    q=Question(1,"What is Python","Easy","Python","Technical",["Programming language"])

    assert q.q=="What is Python"
    assert q.domain=="Python"
    assert q.diff=="Easy"
    assert q.roundType=="Technical"


def test_question_loaded():
    assert len(q_b)>0
    assert isinstance(q_b[0],Question)

def test_crct_Question():
    sess=Session("Neya","Python","Easy","Technical")
    sess.disq()

    for q in sess.selq:
        
        assert q.domain=="Python"
        assert q.diff=="Easy"
        assert q.roundType=="Technical"


