import streamlit as st

st.set_page_config(page_title="수업 참여 보상", page_icon="🎁", layout="centered")

st.title("🎯 수업 참여 보상 안내")
st.write("수업에 적극적으로 참여한 학생들을 위한 보상 목록입니다.")

# 차시 입력
session = st.number_input("차시를 입력하세요 (1~16)", min_value=1, max_value=16, step=1)

# 기본 보상 목록
rewards = {
    1: "야구공(사인펜 포함, 사인 가능)",
    2: "프리미엄 초콜릿 세트",
    3: "게이밍 마우스패드",
    4: "편의점 3천원 상품권",
    5: "무선 이어폰 케이스",
    6: "포켓몬스터 카드 팩",
    7: "스포츠 타월",
    8: "모바일 배경화면(맞춤 디자인)",
    9: "컵라면 3종 세트",
    10: "멀티툴 키링",
    11: "음료 쿠폰(카페 이용 가능)",
    12: "미니 블루투스 스피커",
    13: "한정판 스티커 세트",
    14: "오프라인 보드게임 체험권",
    15: "스포츠 경기 관람권(소규모 이벤트)",
    16: "우정 인증서(이름 기재 및 프레임 제공)"
}

# 게임, 간식 옵션
games = ["피파 온라인", "리그 오브 레전드", "배틀그라운드", "마인크래프트", "스플래툰"]
snacks = ["감자칩", "초콜릿", "젤리", "팝콘", "비스킷"]

if session in rewards:
    st.subheader(f"📌 {session}차시 보상")
    st.write(f"기본 보상: **{rewards[session]}**")

    # 게임 선택
    st.markdown("**🎮 게임 중 하나를 선택하세요:**")
    selected_game = st.selectbox("게임 선택", games)
    st.success(f"선택한 게임: {selected_game}")

    # 간식 선택
    st.markdown("**🍫 간식 중 하나를 선택하세요:**")
    selected_snack = st.selectbox("간식 선택", snacks)
    st.success(f"선택한 간식: {selected_snack}")

    # 상품권 선택 여부 (상품권인 경우만)
    if "상품권" in rewards[session]:
        st.markdown("**🎟 상품권 수령 여부를 선택하세요:**")
        voucher_choice = st.radio("상품권 수령 여부", ["수령", "미수령"], horizontal=True)
        st.info(f"상품권 {voucher_choice} 선택하셨습니다.")

st.caption("※ 실제 보상은 상황에 따라 변경될 수 있습니다.")
