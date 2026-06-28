import streamlit as st
import random
import time

# ==========================================
# 1. 恋爱专属记忆数据库 (已完美保留你修改过的所有内容)
# ==========================================
ROMANTIC_DATABASE = {
    "第一次旅游": "我们第一次旅游，目的地是广州，虽然不是很完美，但我们早已成为了对方不可或缺的那个人！✨",
    "生日": "宝宝，你的生日是09.18，我早已偷偷在心里和手机日历里置顶加粗啦！每年的这一天，我都要陪你一起吹蜡烛，许愿我们一直在一起。🎂",
    "纪念日": "01.12属于我们的恋爱纪念日❤️。谢谢你愿意来到我的世界里，陪我走过这么多春夏秋冬，以后还要一起去更多好玩的地方！",
    "我爱你": "我也超级超级爱你！比昨天多一点，比明天少一点。不管发生什么，我永远在你身后的港湾抱着你，给你无限偏爱。🥰",
    "100天": "我们现在已经167天了，随着时间的增加，我们也变得更爱对方，记得100天的时候你看到我就流下眼泪，遇见你是我人生中最幸福的事情",
}

# 随机情话盲盒
SWEET_QUOTES = [
    "“今天的你，也是宇宙第一可爱！”",
    "“海底月是天上月，眼前人是心上人。”",
    "“众生皆苦，你唯独是草莓味的。”",
    "“遇见你之后，我的每一天都是晴天。”",
    "“想和你一起过日子，不止今天，还有以后的每一天。”"
]

# ==========================================
# 2. 状态机初始化 (彻底解决按钮失灵 & 盲盒刷新问题)
# ==========================================
# 初始化左侧输入框的值
if "search_box" not in st.session_state:
    st.session_state.search_box = ""

# 初始化右侧抽中的情话内容
if "current_quote" not in st.session_state:
    st.session_state.current_quote = "期待地揉揉小手，快点击下方按钮开启今天的盲盒吧！✨"

# ==========================================
# 3. 界面设计（温馨浪漫粉色调）
# ==========================================
st.set_page_config(page_title="💖 专属小助理", layout="wide")

st.markdown("<h1 style='text-align: center; color: #ff4b4b;'>💕 我的女孩专属智能助理 💕</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #666;'>『让AI替我随时随地陪伴你』</p>", unsafe_allow_html=True)
st.markdown("---")

col1, col2 = st.columns([1, 1])

# ----------------- 左侧：恋爱记忆提取器 -----------------
with col1:
    st.header("🔮 恋爱记忆提取器")
    
    st.write("👉 **点击快速激活记忆碎片：**")
    btn_cols = st.columns(3)
    
    # 核心修改：点击按钮时，直接强制更新状态机绑定的文本
    if btn_cols[0].button("❤️ 恋爱纪念日"): 
        st.session_state.search_box = "纪念日"
    if btn_cols[1].button("🎂 你的生日"): 
        st.session_state.search_box = "生日"
    if btn_cols[2].button("💌 我爱你"): 
        st.session_state.search_box = "我爱你"
    
    # 将输入框的值与状态机完全绑定
    user_query = st.text_input(
        "可以输入：第一次旅游、纪念日、我爱你、生日、100天", 
        key="search_box"
    )

# ----------------- 右侧：情话盲盒实时刷新 -----------------
with col2:
    st.header("✨ 每日情话盲盒")
    st.write("点击下方按钮，可以无限次随机刷新我想对你说的心里话：")
    
    # 当点击“抽盲盒”按钮时
    if st.button("🎁 开启今日盲盒", type="primary"):
        with st.spinner("正在为你从银河系采摘情话..."):
            time.sleep(0.3)
        st.balloons()  # 飘气球特效
        # 核心修改：从列表里随机挑一句，放进状态机，实现一键刷新
        st.session_state.current_quote = random.choice(SWEET_QUOTES)
    
    # 动态渲染当前抽到的情话
    st.success(st.session_state.current_quote)

# ==========================================
# 4. 核心匹配逻辑 (保持你修改过的判断分支)
# ==========================================
if user_query:
    final_reply = "宝宝，这个密码我还没解锁...你可以输入‘生日’或者‘我爱你’试试，或者等我悄悄在代码里加上属于我们的新秘密！😘"
    matched_topic = "未知领域"
    
    for key, val in ROMANTIC_DATABASE.items():
        if key in user_query:
            final_reply = val
            matched_topic = key
            break
            
    with col1:
        st.markdown("### 💌 专属小助理回复：")
        st.info(final_reply)
        
    with col2:
        st.markdown("### 🛠️ 后端爱意指数路径")
        st.json({
            "当前心情 (Status)": "超级想你 (Missing_You_Mode)",
            "匹配记忆 (Topic)": matched_topic,
            "爱意指数 (Love Score)": "10000% (满值溢出)",
            "浪漫边界防护 (Safety)": "本系统内嵌对你的绝对偏爱，拒绝一切外部其他人员访问。🔒"
        })