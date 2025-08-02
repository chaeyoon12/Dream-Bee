import streamlit as st
from career_result_messages import get_result_message
from career_counseling_texts import get_counseling_intro, get_counseling_result, get_counseling_closing

st.set_page_config(page_title="드림비 성향 검사", page_icon="🐝")

st.title("🐝 드림비 - 진로 성향 맞춤 검사")

questions = {
    "인문": ["책을 읽는 것이 즐겁다.", "문학이나 역사 이야기에 관심이 많다.", "다른 사람의 생각을 이해하고 공감하는 편이다."],
    "자연": ["자연 현상이나 과학 다큐를 좋아한다.", "실험을 통해 배우는 것을 좋아한다.", "숫자나 공식에 거부감이 없다."],
    "사회": ["사회 문제에 관심이 많다.", "토론이나 발표를 좋아한다.", "사람들과 어울려 이야기 나누는 것을 좋아한다."],
    "공학": ["기계를 분해하거나 만드는 것을 좋아한다.", "프로그래밍, 컴퓨터에 흥미가 있다.", "문제를 해결하는 걸 좋아한다."],
    "예체능": ["그림, 음악, 춤 등 예술 활동이 좋다.", "감정을 표현하는 활동에 끌린다.", "운동이나 신체활동을 즐긴다."]
}

scores = {k: 0 for k in questions.keys()}

st.markdown("### 아래 문항을 보고 나에게 맞는 정도를 선택해 주세요.")

for category, qs in questions.items():
    for q in qs:
        score = st.radio(
            q,
            options=[1, 2, 3, 4, 5],
            format_func=lambda x: {
                1: "💜 비동의",
                2: "😐 약간 비동의",
                3: "⚪ 중립",
                4: "🙂 약간 동의",
                5: "💚 동의"
            }[x],
            horizontal=True,
            key=q
        )
        scores[category] += score

if st.button("🐝 결과 보기"):
    top_area = max(scores, key=scores.get)
    st.success("🎉 당신에게 가장 잘 어울리는 계열은: **{}** 입니다!".format(top_area))
    st.markdown("---")
    st.info(get_result_message(top_area))
    st.markdown("---")
    st.subheader("🧭 드림비 상담 시작!")
    st.write(get_counseling_intro())
    st.write(get_counseling_result(top_area))
    st.write(get_counseling_closing())