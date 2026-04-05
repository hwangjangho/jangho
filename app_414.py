import streamlit as st

def calculate_split():
    # 웹 페이지 제목 및 설명
    st.title("모임 회비 관리 계산기")
    st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

    # 좌측 입력 섹션과 우측 결과 섹션을 위한 컬럼 배치
    col1, col2 = st.columns(2)

    with col1:
        # 사용자 입력값 수집
        total_bill = st.number_input("총 금액(원)", min_value=0, value=100000, step=1000)
        num_people = st.number_input("인원 수(명)", min_value=1, value=4, step=1)
        tip_percentage = st.slider("팁/서비스 비용(%)", min_value=0, max_value=50, value=10)

    # 계산 로직
    total_tip = total_bill * (tip_percentage / 100)
    grand_total = total_bill + total_tip
    amount_per_person = grand_total / num_people

    with col2:
        # 계산 결과 표시
        st.write("### 계산 결과")
        st.metric(label="1인당 금액(원)", value=f"{int(amount_per_person):,}원")
        st.metric(label="팁 포함 총 금액(원)", value=f"{int(grand_total):,}원")

    # 하단 버튼 레이아웃
    c1, c2 = st.columns([1, 1])
    with c1:
        if st.button("Clear"):
            st.rerun() # 페이지 초기화
    with c2:
        if st.button("Submit"):
            st.success("계산이 완료되었습니다.")

# 프로그램 실행
if __name__ == "__main__":
    calculate_split()