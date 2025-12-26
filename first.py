import streamlit as st
import pandas as pd
import numpy as np

# ----------------------
# 全局配置
st.set_page_config(
    page_title="广西职业师范学院综合平台",
    layout="wide",
    page_icon="🎓"
)

# ----------------------
# 侧边栏导航（核心：用selectbox实现页面切换）
st.sidebar.title("导航菜单")
page = st.sidebar.selectbox(
    "选择页面",
    ["首页", "个人简历生成器", "南宁美食数据"]
)


# ================ 1. 首页 ================
if page == "首页":
    # 顶部标题
    st.title("广西职业师范学院")
    # 列容器：展示校园图+简介
    col_img, col_text = st.columns([2, 3])
    with col_img:
        st.image(
            "data:image/webp;base64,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",
            use_container_width=True,
            caption="校徽"
        )
    with col_text:
        st.subheader("学校简介")
        # 扩展器：折叠长文本，保持页面简洁
        with st.expander("查看详情", expanded=True):
            st.write("""
            中国广西壮族自治区南宁市境内公办高校
            广西职业师范学院（GuangXi Vocational Normal University），坐落于广西壮族自治区南宁市，是广西壮族自治区人民政府直属、自治区教育厅主管的公办全日制普通本科学校，入选教育部 “新工科”研究与实践项目。
            """)


# ================ 2. 个人简历生成器 ================
elif page == "个人简历生成器":
    st.title("个人简历生成器")
    # 列容器：表单+预览
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📝 个人信息表单")
        name = st.text_input("姓名")
        position = st.text_input("职位")
        phone = st.text_input("电话")
        email = st.text_input("邮箱")
        birth_date = st.date_input("出生日期")
        gender = st.radio("性别", ["男", "女", "其他"])
        education = st.selectbox("学历", ["本科", "硕士", "博士", "其他"])
        languages = st.multiselect("语言能力", ["中文", "英语", "日语", "法语", "玛卡巴卡"])
        skills = st.multiselect("技能", ["Java", "HTML/CSS", "机器学习", "Python", "啥也不会"])
        # 修复滑块范围（原100-3000不合理）
        experience = st.slider("工作经验（年）", 0, 30, 3)
        # 修复薪资滑块（原min=max不合理）
        salary_min, salary_max = st.slider(
            "期望薪资范围（元）",
            min_value=5000,
            max_value=50000,
            value=(15000, 30000)
        )
        bio = st.text_area("个人简介", height=150)
        contact_time = st.time_input("每日最佳联系时间")
        uploaded_file = st.file_uploader("上传个人照片")

    with col2:
        st.markdown("### 📄 简历实时预览")
        if name:
            st.header(name)
            if uploaded_file:
                st.image(uploaded_file, width=150)
            
            # 列容器：紧凑展示基本信息
            info_col1, info_col2 = st.columns(2)
            with info_col1:
                if position: st.write(f"**职位**：{position}")
                if phone: st.write(f"**电话**：{phone}")
                if email: st.write(f"**邮箱**：{email}")
                if birth_date: st.write(f"**出生日期**：{birth_date}")
            with info_col2:
                if gender: st.write(f"**性别**：{gender}")
                if education: st.write(f"**学历**：{education}")
                if experience: st.write(f"**工作经验**：{experience}年")
                if salary_min: st.write(f"**期望薪资**：{salary_min}-{salary_max}元")
            
            # 扩展器：折叠技能/简介
            with st.expander("专业技能", expanded=True):
                if skills:
                    for skill in skills:
                        st.write(f"- {skill}")
            with st.expander("个人简介", expanded=True):
                if bio:
                    st.write(bio)
            if contact_time:
                st.write(f"**最佳联系时间**：{contact_time}")


# ================ 3. 南宁美食数据 ================
elif page == "南宁美食数据":
    # 数据准备
    restaurants_data = {
        "餐厅": ["星艺会尝不忘", "高峰柠檬鸭", "复记老友粉", "好友缘", "西冷牛排店"],
        "类型": ["中餐", "中餐", "快餐", "自助餐", "西餐"],
        "评分": [4.2, 4.5, 4.0, 4.7, 4.3],
        "人均消费(元)": [15, 20, 25, 35, 50],
        "latitude": [22.853838, 22.965046, 22.812200, 22.809105, 22.839699],
        "longitude": [108.222177, 108.353921, 108.266629, 108.378664, 108.245804],
        "推荐菜品": [
            "特色小炒、汤粉",
            "柠檬鸭、酸嘢",
            "老友粉、炸嘢",
            "特色套餐、地方小吃",
            "牛排、意面"
        ]
    }
    df_rest = pd.DataFrame(restaurants_data)

    months = [f"{i:02d}月" for i in range(1, 13)]
    np.random.seed(42)
    price_trend = {
        "月份": months,
        "星艺会尝不忘": np.random.normal(15, 1, 12).round(1),
        "高峰柠檬鸭": np.random.normal(20, 1.5, 12).round(1),
        "复记老友粉": np.random.normal(25, 0.8, 12).round(1),
        "好友缘": np.random.normal(35, 2, 12).round(1),
        "西冷牛排店": np.random.normal(50, 2.5, 12).round(1)
    }
    df_trend = pd.DataFrame(price_trend)

    peak_hours = {
        "时段": ["11:00", "11:30", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30", "16:00", "16:30", "17:00", "17:30", "18:00", "18:30", "19:00", "19:30", "20:00", "20:30"],
        "复记老友粉": np.random.randint(115, 130, 20),
        "星艺会尝不忘": np.random.randint(120, 140, 20),
        "高峰柠檬鸭": np.random.randint(110, 135, 20)
    }
    df_peak = pd.DataFrame(peak_hours)

    # 1. 地图
    st.map(df_rest[["latitude", "longitude"]], zoom=11, use_container_width=True)

    # 2. 评分条形图
    st.subheader("餐厅评分")
    st.bar_chart(df_rest.set_index("餐厅")["评分"], height=180, use_container_width=True)

    # 3. 价格折线图
    st.subheader("不同餐厅价格趋势")
    st.line_chart(df_trend.set_index("月份"), height=180, use_container_width=True)

    # 4. 高峰时段面积图
    st.subheader("用餐高峰时段")
    st.area_chart(df_peak.set_index("时段"), height=180, use_container_width=True)

    # 5. 餐厅详情（列容器）
    st.subheader("餐厅详情")
    selected_rest = st.selectbox("选择餐厅", df_rest["餐厅"], index=3, label_visibility="collapsed")
    rest_info = df_rest[df_rest["餐厅"] == selected_rest].iloc[0]
    col_detail1, col_detail2 = st.columns(2)
    with col_detail1:
        st.write(f"**{rest_info['餐厅']}**")
        st.write(f"评分：{rest_info['评分']}/5.0")
        st.write(f"人均消费：{rest_info['人均消费(元)']}元")
    with col_detail2:
        st.write("**推荐菜品**：")
        for dish in rest_info["推荐菜品"].split("、"):
            st.write(f"• {dish}")

    # 6. 拥挤程度
    st.subheader("当前拥挤程度")
    st.progress(94)
    st.caption("94% 拥挤")

    # 7. 午餐推荐
    st.subheader("今日午餐推荐")
    if st.button("帮我选午餐", use_container_width=True):
        st.success("推荐：星艺会尝不忘(中餐)")
    st.image(
        "https://ts1.tc.mm.bing.net/th/id/R-C.69bd238ed57c8ff23a1db550a5c63b46?rik=xfenWneRgEEotA&riu=http%3a%2f%2fcp1.douguo.net%2fupload%2fcaiku%2f3%2f1%2fa%2fyuan_319e2b2cf6e433e31d93ef3e3f868a5a.jpg&ehk=zyTrOISq%2btfwz5qZ8Z850LG3UgiroZ5VbYVjjQwZXSI%3d&risl=&pid=ImgRaw&r=0",
        use_container_width=True
    )
