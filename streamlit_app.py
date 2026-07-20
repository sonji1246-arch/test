import base64
import streamlit as st
from runwayml import RunwayML, TaskFailedError

# ---- Runway API 클라이언트 준비 ----
# Streamlit Cloud > App settings > Secrets 에 아래처럼 등록되어 있어야 함
# RUNWAY_API_KEY = "실제_키"
try:
    api_key = st.secrets["RUNWAY_API_KEY"]
    client = RunwayML(api_key=api_key)
    key_loaded = True
except Exception:
    client = None
    key_loaded = False

st.title("AI 이미지·영상 생성기")
st.write("이미지를 올리고 원하는 내용을 설명하면, AI가 이미지나 영상을 만들어줍니다.")

if key_loaded:
    st.caption("✅ Runway API 키가 연결되어 있습니다.")
else:
    st.caption("⚠️ Runway API 키가 설정되지 않았습니다. Secrets에 RUNWAY_API_KEY를 등록해주세요.")

prompt = st.text_area("어떤 이미지/영상을 만들고 싶은지 설명해주세요")

uploaded_file = st.file_uploader("참고할 이미지를 올려주세요 (선택)", type=["png", "jpg", "jpeg"])

# 올린 이미지를 Runway가 이해할 수 있는 형태(base64 data URI)로 미리 변환해둠
image_data_uri = None
if uploaded_file is not None:
    st.image(uploaded_file, caption="올린 이미지")
    image_bytes = uploaded_file.getvalue()
    base64_str = base64.b64encode(image_bytes).decode("utf-8")
    image_data_uri = f"data:{uploaded_file.type};base64,{base64_str}"

col1, col2 = st.columns(2)
with col1:
    generate_image = st.button("이미지 생성하기")
with col2:
    generate_video = st.button("영상 생성하기")

# ---- 이미지 생성 ----
if generate_image:
    if not key_loaded:
        st.error("API 키가 없어서 실행할 수 없습니다.")
    elif not prompt:
        st.error("먼저 설명을 입력해주세요.")
    else:
        with st.spinner("이미지를 만드는 중입니다... (약 10~30초 소요)"):
            try:
                kwargs = dict(model="gen4_image", ratio="1920:1080", prompt_text=prompt)
                if image_data_uri:
                    # 올린 이미지를 스타일 참고용으로 함께 전달
                    kwargs["reference_images"] = [{"uri": image_data_uri}]
                task = client.text_to_image.create(**kwargs).wait_for_task_output()
                st.success("이미지 생성 완료!")
                st.image(task.output[0])
            except TaskFailedError as e:
                st.error(f"이미지 생성에 실패했습니다: {e.task_details}")
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")

# ---- 영상 생성 ----
if generate_video:
    if not key_loaded:
        st.error("API 키가 없어서 실행할 수 없습니다.")
    elif not prompt:
        st.error("먼저 설명을 입력해주세요.")
    else:
        with st.spinner("영상을 만드는 중입니다... (1~3분 정도 걸릴 수 있어요)"):
            try:
                kwargs = dict(model="gen4.5", ratio="1280:720", duration=5, prompt_text=prompt)
                if image_data_uri:
                    kwargs["prompt_image"] = image_data_uri
                # 이미지가 없으면 텍스트만으로 영상을 만드는 text-to-video 모드로 동작
                task = client.image_to_video.create(**kwargs).wait_for_task_output()
                st.success("영상 생성 완료!")
                st.video(task.output[0])
            except TaskFailedError as e:
                st.error(f"영상 생성에 실패했습니다: {e.task_details}")
            except Exception as e:
                st.error(f"오류가 발생했습니다: {e}")
