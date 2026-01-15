import streamlit as st

# 設定網頁標題
st.set_page_config(page_title="社工評估資源助手", layout="wide")
st.title("📋 社工需求評估與資源建議小助手")

st.markdown("---")

# 建立左側選單與右側結果
col1, col2 = st.columns([1, 1])

with col1:
    st.header("🔍 主要問題勾選")
    
    # 1. 經濟支持
    expander_econ = st.expander("💰 經濟支持", expanded=True)
    with expander_econ:
        q_econ_1 = st.checkbox("急難救助")
        q_econ_2 = st.checkbox("醫療費用")
        q_econ_3 = st.checkbox("機構(照顧)費用")
        q_econ_4 = st.checkbox("失業津貼")

    # 2. 生活支持
    expander_life = st.expander("🏠 生活支持")
    with expander_life:
        q_life_1 = st.checkbox("物資協助")
        q_life_2 = st.checkbox("居住協助(租屋補助)")
        q_life_3 = st.checkbox("法律權益")

    # 3. 兒少照顧
    expander_child = st.expander("🧒 兒少照顧")
    with expander_child:
        q_child_1 = st.checkbox("早期療育")
        q_child_2 = st.checkbox("課後照顧")
        q_child_3 = st.checkbox("托育服務")

with col2:
    st.header("💡 建議提供資源")
    
    # 根據勾選內容顯示建議
    has_selection = False
    
    if q_econ_3: # 機構(照顧)費用
        st.info("📌 **資源建議：身心障礙者日間照顧及住宿式照顧費用補助**\n\n- **說明：** 針對安置於機構之身障者提供費補助。\n- **窗口：** 各區社會福利服務中心。")
        has_selection = True
        
    if q_econ_1: # 急難救助
        st.info("📌 **資源建議：臺北市強化社會安全網急難救助**\n\n- **說明：** 遭遇突發事故致生活陷於困境者。\n- **窗口：** 戶籍地公所社會課。")
        has_selection = True

    if q_child_1: # 早期療育
        st.info("📌 **資源建議：早期療育費用補助**\n\n- **說明：** 補助早療交通費及自費評估費。\n- **窗口：** 早期療育資源中心。")
        has_selection = True

    if not has_selection:
        st.write("請在左側勾選個案需求，系統將自動媒合資源。")

st.markdown("---")
# 自動生成報告草稿
if st.button("📝 生成評估報告草稿"):
    report_text = "【初步評估報告】\n"
    if q_econ_3: report_text += "- 個案有機構安置需求，經濟負擔沉重。\n"
    if q_child_1: report_text += "- 兒少疑似有發展遲緩現象，需安排早療鑑定。\n"
    st.text_area("您可以直接複製這段文字到紀錄系統：", value=report_text, height=150)
    