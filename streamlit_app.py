import streamlit as st

# 화면 제목
st.title("AI 이미지·영상 생성기")

# 화면 설명
st.write("이미지를 올리고 원하는 내용을 설명하면, AI가 이미지나 영상을 만들어줍니다.")

# 사용자가 텍스트를 입력하는 칸
prompt = st.text_area("어떤 이미지/영상을 만들고 싶은지 설명해주세요")

# 사용자가 이미지 파일을 올리는 칸
uploaded_file = st.file_uploader("참고할 이미지를 올려주세요 (선택)", type=["png", "jpg", "jpeg"])

# 올린 이미지가 있으면 화면에 미리 보여주기
if uploaded_file is not None:
    st.image(uploaded_file, caption="올린 이미지")

# 버튼 두 개를 가로로 나란히 배치
col1, col2 = st.columns(2)

with col1:
    if st.button("이미지 생성하기"):
        st.warning("아직 기능이 연결되지 않았습니다.")

with col2:
    if st.button("영상 생성하기"):
        st.warning("아직 기능이 연결되지 않았습니다.")
