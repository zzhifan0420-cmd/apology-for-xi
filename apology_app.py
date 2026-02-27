import streamlit as st
import base64

# ===================== 基础配置 =====================
st.set_page_config(
    page_title="西西大王，和好吧～",
    page_icon="🥺",
    layout="centered"
)

# 自定义样式（适配手机）
st.markdown("""
    <style>
    .stApp {text-align: center;}
    .big-btn {font-size: 18px !important; padding: 12px 24px !important; border-radius: 10px !important; width: 100% !important;}
    .huge-btn {font-size: 22px !important; padding: 15px 30px !important; border-radius: 15px !important; width: 100% !important;}
    .sad-text {font-size: 24px !important; color: #e63946 !important; font-weight: bold !important;}
    .stButton > button:disabled {background-color: #cccccc !important; color: #666666 !important;}
    </style>
    """, unsafe_allow_html=True)


# ===================== 工具函数 =====================
def img_to_base64(img_path):
    """图片转base64，避免路径问题"""
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()


# ===================== 初始化状态 =====================
if "click_count" not in st.session_state:
    st.session_state.click_count = 0

# ===================== 加载图片 =====================
try:
    normal_img = img_to_base64("images/panda_normal.png")
    sad_img = img_to_base64("images/panda_sad.png")
    sadder_img = img_to_base64("images/panda_sadder.png")
except FileNotFoundError:
    st.error("⚠️ 找不到图片！请检查images文件夹里的图片文件名是否正确")
    st.stop()

# ===================== 核心交互 =====================
# 第一阶段：初始状态
if st.session_state.click_count == 0:
    st.markdown("<h1>可以跟我和好吗？</h1>", unsafe_allow_html=True)
    st.image(f"data:image/png;base64,{normal_img}", width=400)

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        if st.button("和好 🥰", use_container_width=True, type="primary"):
            st.success("🎉 西西最好了！")
            st.balloons()
    with col2:
        if st.button("不同意 😭", use_container_width=True):
            st.session_state.click_count = 1
            st.rerun()

# 第二阶段：第一次点击不同意
elif st.session_state.click_count == 1:
    st.markdown("<h1 class='sad-text'>西，真的不再考虑一下吗？</h1>", unsafe_allow_html=True)
    st.image(f"data:image/png;base64,{sad_img}", width=400)

    col1, col2 = st.columns(2, gap="medium")
    with col1:
        if st.button("和好 🥺", use_container_width=True, type="primary", key="btn1"):
            st.success("🎉 西西最好了！")
            st.balloons()
    with col2:
        st.button("不要？", use_container_width=True, disabled=True)
        if st.button("还是不要 😢", use_container_width=True, key="btn2"):
            st.session_state.click_count = 2
            st.rerun()

# 第三阶段：第二次点击不同意
elif st.session_state.click_count == 2:
    st.markdown("<h1 class='sad-text'>别生气了，生气西就不好看了～🥺</h1>", unsafe_allow_html=True)
    st.image(f"data:image/png;base64,{sadder_img}", width=450)

    if st.button("和好好不好 🥹", use_container_width=True, type="primary", key="btn3"):
        st.success("🎉 西西最好了！")
        st.balloons()

    st.button("再考虑一下？", use_container_width=True, disabled=True)