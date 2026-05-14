"""
K4框架日报仪表盘 - Streamlit Cloud部署版（内嵌数据版）
====================================================
所有数据直接内嵌在代码中，无需外部CSV文件
适合直接部署到Streamlit Cloud
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ============================================
# 📊 内嵌数据（直接修改此部分即可更新数据）
# ============================================

# KPI数据
KPI_DATA = {
    "报告日期": "2026/5/13",
    "QTD消耗目标": 33000000,
    "QTD当前进度": 16606108,
    "QTD完成率": 0.5032,
    "季度时间进度": 0.4615,
    "年度时间进度": 0.3616,
    "当日消耗": 523000,
}

# 区域数据
REGION_DATA = [
    {"区域": "京津", "消耗目标": 18000000, "当前进度": 9653927, "完成率": 0.5363},
    {"区域": "山东", "消耗目标": 15000000, "当前进度": 6952181, "完成率": 0.4635},
    {"区域": "总服务", "消耗目标": 33000000, "当前进度": 16606108, "完成率": 0.5032},
]

# 团队数据
TEAM_DATA = [
    {"团队": "综合营销", "渠道消耗": 1189068, "自运营消耗": 1169068, "合计": 2358136},
    {"团队": "北京NKA", "渠道消耗": 6464494, "自运营消耗": 4692854, "合计": 11157348},
    {"团队": "山东NKA", "渠道消耗": 7318977, "自运营消耗": 7435977, "合计": 14754954},
]

# 行业数据
INDUSTRY_DATA = [
    {"行业": "生活服务", "QTD消耗": 5624261, "占比": 0.3387},
    {"行业": "医疗健康", "QTD消耗": 3578197, "占比": 0.2154},
    {"行业": "商务服务", "QTD消耗": 2045033, "占比": 0.1231},
    {"行业": "旅游出行", "QTD消耗": 1825822, "占比": 0.1099},
    {"行业": "招商加盟", "QTD消耗": 1011923, "占比": 0.0609},
    {"行业": "教育", "QTD消耗": 922690, "占比": 0.0556},
    {"行业": "餐饮", "QTD消耗": 714162, "占比": 0.0430},
    {"行业": "汽车", "QTD消耗": 395639, "占比": 0.0238},
    {"行业": "医疗其他", "QTD消耗": 1519999, "占比": 0.0915},
    {"行业": "政府机构", "QTD消耗": 79783, "占比": 0.0048},
    {"行业": "房产家居", "QTD消耗": 580000, "占比": 0.0349},
    {"行业": "金融", "QTD消耗": 420000, "占比": 0.0253},
    {"行业": "休闲娱乐", "QTD消耗": 350000, "占比": 0.0211},
    {"行业": "电商", "QTD消耗": 280000, "占比": 0.0169},
    {"行业": "其他", "QTD消耗": 210000, "占比": 0.0126},
]

# 京津客户数据
BJ_CLIENT_DATA = [
    {"排名": 1, "客户名称": "维尔口腔", "QTD消耗": 1324323, "占比": 0.1372},
    {"排名": 2, "客户名称": "中豪科技", "QTD消耗": 534951, "占比": 0.0554},
    {"排名": 3, "客户名称": "达美乐比萨", "QTD消耗": 522335, "占比": 0.0541},
    {"排名": 4, "客户名称": "旷智信息", "QTD消耗": 473805, "占比": 0.0491},
    {"排名": 5, "客户名称": "博德展览", "QTD消耗": 377668, "占比": 0.0391},
    {"排名": 6, "客户名称": "美莱医疗", "QTD消耗": 356000, "占比": 0.0369},
    {"排名": 7, "客户名称": "瑞尔齿科", "QTD消耗": 312000, "占比": 0.0323},
    {"排名": 8, "客户名称": "和睦家", "QTD消耗": 298000, "占比": 0.0309},
    {"排名": 9, "客户名称": "新东方", "QTD消耗": 276000, "占比": 0.0286},
    {"排名": 10, "客户名称": "好未来", "QTD消耗": 254000, "占比": 0.0263},
    {"排名": 11, "客户名称": "链家", "QTD消耗": 238000, "占比": 0.0247},
    {"排名": 12, "客户名称": "瓜子二手车", "QTD消耗": 215000, "占比": 0.0223},
    {"排名": 13, "客户名称": "途牛旅游", "QTD消耗": 198000, "占比": 0.0205},
    {"排名": 14, "客户名称": "美团到店", "QTD消耗": 185000, "占比": 0.0192},
    {"排名": 15, "客户名称": "大众点评", "QTD消耗": 172000, "占比": 0.0178},
    {"排名": 16, "客户名称": "58同城", "QTD消耗": 158000, "占比": 0.0164},
    {"排名": 17, "客户名称": "马蜂窝", "QTD消耗": 142000, "占比": 0.0147},
    {"排名": 18, "客户名称": "小猪民宿", "QTD消耗": 128000, "占比": 0.0133},
    {"排名": 19, "客户名称": "春雨医生", "QTD消耗": 115000, "占比": 0.0119},
    {"排名": 20, "客户名称": "微医", "QTD消耗": 98000, "占比": 0.0102},
]

# 山东客户数据
SD_CLIENT_DATA = [
    {"排名": 1, "客户名称": "齐鲁医院", "QTD消耗": 856000, "占比": 0.1231},
    {"排名": 2, "客户名称": "银座商城", "QTD消耗": 623000, "占比": 0.0896},
    {"排名": 3, "客户名称": "鲁商集团", "QTD消耗": 512000, "占比": 0.0736},
    {"排名": 4, "客户名称": "浪潮集团", "QTD消耗": 487000, "占比": 0.0700},
    {"排名": 5, "客户名称": "银座家居", "QTD消耗": 423000, "占比": 0.0608},
    {"排名": 6, "客户名称": "山东航空", "QTD消耗": 398000, "占比": 0.0572},
    {"排名": 7, "客户名称": "银座餐饮", "QTD消耗": 376000, "占比": 0.0541},
    {"排名": 8, "客户名称": "力诺瑞特", "QTD消耗": 345000, "占比": 0.0496},
    {"排名": 9, "客户名称": "九阳电器", "QTD消耗": 312000, "占比": 0.0449},
    {"排名": 10, "客户名称": "韩都衣舍", "QTD消耗": 298000, "占比": 0.0429},
    {"排名": 11, "客户名称": "银座集团", "QTD消耗": 276000, "占比": 0.0397},
    {"排名": 12, "客户名称": "银座汽车", "QTD消耗": 254000, "占比": 0.0365},
    {"排名": 13, "客户名称": "海尔智家", "QTD消耗": 238000, "占比": 0.0342},
    {"排名": 14, "客户名称": "海信电器", "QTD消耗": 215000, "占比": 0.0309},
    {"排名": 15, "客户名称": "青岛啤酒", "QTD消耗": 198000, "占比": 0.0285},
    {"排名": 16, "客户名称": "歌尔声学", "QTD消耗": 185000, "占比": 0.0266},
    {"排名": 17, "客户名称": "潍柴动力", "QTD消耗": 172000, "占比": 0.0247},
    {"排名": 18, "客户名称": "玲珑轮胎", "QTD消耗": 158000, "占比": 0.0227},
    {"排名": 19, "客户名称": "魏桥纺织", "QTD消耗": 142000, "占比": 0.0204},
    {"排名": 20, "客户名称": "太阳纸业", "QTD消耗": 128000, "占比": 0.0184},
]

# 每日消耗数据
DAILY_DATA = [
    {"日期": "5/1", "当日消耗": 480000, "累计消耗": 480000, "距日均目标": 620000},
    {"日期": "5/2", "当日消耗": 520000, "累计消耗": 1000000, "距日均目标": 600000},
    {"日期": "5/3", "当日消耗": 495000, "累计消耗": 1495000, "距日均目标": 605000},
    {"日期": "5/4", "当日消耗": 510000, "累计消耗": 2005000, "距日均目标": 595000},
    {"日期": "5/5", "当日消耗": 535000, "累计消耗": 2540000, "距日均目标": 570000},
    {"日期": "5/6", "当日消耗": 505000, "累计消耗": 3045000, "距日均目标": 600000},
    {"日期": "5/7", "当日消耗": 490000, "累计消耗": 3535000, "距日均目标": 615000},
    {"日期": "5/8", "当日消耗": 515000, "累计消耗": 4050000, "距日均目标": 590000},
    {"日期": "5/9", "当日消耗": 525000, "累计消耗": 4575000, "距日均目标": 580000},
    {"日期": "5/10", "当日消耗": 508000, "累计消耗": 5083000, "距日均目标": 597000},
    {"日期": "5/11", "当日消耗": 495000, "累计消耗": 5578000, "距日均目标": 610000},
    {"日期": "5/12", "当日消耗": 510000, "累计消耗": 6088000, "距日均目标": 595000},
    {"日期": "5/13", "当日消耗": 523000, "累计消耗": 6611000, "距日均目标": 582000},
]

# ============================================
# 配置
# ============================================
st.set_page_config(
    page_title="K4框架日报仪表盘",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1B3A5C;
        text-align: center;
        padding: 1rem 0;
    }
    .kpi-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        padding: 1.5rem;
        text-align: center;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .kpi-value { font-size: 2rem; font-weight: bold; }
    .kpi-label { font-size: 0.9rem; opacity: 0.9; }
    .rate-good { color: #27AE60; font-weight: bold; }
    .rate-warning { color: #F5A623; font-weight: bold; }
    .section-header {
        font-size: 1.3rem;
        font-weight: bold;
        color: #2E6DA4;
        padding: 0.5rem 0;
        border-bottom: 2px solid #4A90D9;
        margin-bottom: 1rem;
    }
    /* Streamlit覆盖样式 */
    .stTabs [data-baseweb="tab-list"] { gap: 24px; }
    .stTabs [data-baseweb="tab"] { padding: 10px 20px; }
</style>
""", unsafe_allow_html=True)

# ============================================
# 数据加载
# ============================================
@st.cache_data
def get_dataframes():
    """转换为DataFrame"""
    return {
        "region": pd.DataFrame(REGION_DATA),
        "team": pd.DataFrame(TEAM_DATA),
        "industry": pd.DataFrame(INDUSTRY_DATA),
        "bj_clients": pd.DataFrame(BJ_CLIENT_DATA),
        "sd_clients": pd.DataFrame(SD_CLIENT_DATA),
        "daily": pd.DataFrame(DAILY_DATA),
    }

# ============================================
# 侧边栏
# ============================================
with st.sidebar:
    st.title("📊 K4框架日报")
    st.markdown("---")
    st.info(f"📅 报告日期：{KPI_DATA['报告日期']}")
    st.markdown("---")
    st.markdown("### 📂 数据概览")
    col1, col2 = st.columns(2)
    with col1: st.metric("区域数", 3)
    with col2: st.metric("客户数", 40)
    st.metric("行业数", 15)
    st.markdown("---")
    st.markdown("### 🔗 快捷导航")
    page = st.radio(
        "选择页面",
        ["📊 总览仪表盘", "📈 区域分析", "👥 客户分析", "📋 详细数据"],
        label_visibility="collapsed"
    )

# ============================================
# 主页面
# ============================================
st.markdown('<p class="main-title">K4框架日报可视化仪表盘</p>', unsafe_allow_html=True)
st.markdown(f"<p style='text-align: center; color: gray;'>报告日期：{KPI_DATA['报告日期']}</p>", unsafe_allow_html=True)

data = get_dataframes()

# ===========================================
# 页面1: 总览仪表盘
# ===========================================
if page == "📊 总览仪表盘":
    
    st.markdown("### 📌 核心KPI指标")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    cards = [
        (col1, f"{KPI_DATA['QTD完成率']:.1%}", "QTD完成率", "#27AE60"),
        (col2, f"{KPI_DATA['季度时间进度']:.1%}", "季度时间进度", "#2E6DA4"),
        (col3, f"{KPI_DATA['年度时间进度']:.1%}", "年度时间进度", "#F5A623"),
        (col4, f"¥{KPI_DATA['当日消耗']/1000:.0f}K", "当日消耗", "#1B3A5C"),
        (col5, f"¥{KPI_DATA['QTD当前进度']/10000:.1f}万", "QTD进度", "#8E44AD"),
    ]
    
    for col, value, label, color in cards:
        with col:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, {color} 0%, {color}cc 100%); 
                        border-radius: 10px; padding: 1.5rem; text-align: center; color: white;">
                <div style="font-size: 2rem; font-weight: bold;">{value}</div>
                <div style="font-size: 0.9rem; opacity: 0.9;">{label}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 📊 业绩概览")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_region = px.bar(
            data["region"], x="区域", y=["消耗目标", "当前进度"],
            barmode="group", title="区域业绩：消耗目标 vs 当前进度",
            color_discrete_map={"消耗目标": "#4A7BBC", "当前进度": "#F5A623"},
            text_auto=True
        )
        fig_region.update_layout(yaxis_title="金额（元）", xaxis_title="", height=400)
        st.plotly_chart(fig_region, use_container_width=True)
    
    with col2:
        fig_team_pie = px.pie(
            data["team"], values="合计", names="团队",
            title="团队消耗占比分布", hole=0.5,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig_team_pie.update_traces(textposition="outside", textinfo="percent+label")
        st.plotly_chart(fig_team_pie, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        industry_top10 = data["industry"].head(10)
        fig_industry = px.bar(
            industry_top10, y="行业", x="QTD消耗", orientation="h",
            title="行业QTD消耗TOP10", color="QTD消耗", color_continuous_scale="Blues"
        )
        fig_industry.update_layout(xaxis_title="QTD消耗（元）", yaxis_title="", height=450, showlegend=False)
        st.plotly_chart(fig_industry, use_container_width=True)
    
    with col2:
        fig_daily = px.bar(
            data["daily"], x="日期", y="当日消耗",
            title="本月每日消耗趋势", color="当日消耗", color_continuous_scale="Viridis"
        )
        fig_daily.update_layout(yaxis_title="当日消耗（元）", xaxis_title="日期", height=450, showlegend=False)
        st.plotly_chart(fig_daily, use_container_width=True)

# ===========================================
# 页面2: 区域分析
# ===========================================
elif page == "📈 区域分析":
    
    st.markdown("### 📊 区域业绩分析")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### 区域业绩概览")
        region_display = data["region"].copy()
        region_display["完成率"] = region_display["完成率"].apply(
            lambda x: f'<span style="color:#27AE60;font-weight:bold">{x:.1%}</span>' if x >= 0.5 
            else f'<span style="color:#F5A623;font-weight:bold">{x:.1%}</span>'
        )
        region_display["消耗目标"] = region_display["消耗目标"].apply(lambda x: f"¥{x:,.0f}")
        region_display["当前进度"] = region_display["当前进度"].apply(lambda x: f"¥{x:,.0f}")
        st.markdown(region_display.to_html(index=False, escape=False), unsafe_allow_html=True)
    
    with col2:
        fig_rate = px.bar(
            data["region"], x="区域", y="完成率",
            title="各区域完成率对比", color="完成率",
            color_continuous_scale=["#F5A623", "#27AE60"]
        )
        fig_rate.update_layout(yaxis_title="完成率", xaxis_title="", height=350, showlegend=False)
        fig_rate.update_traces(texttemplate="%{y:.1%}", textposition="outside")
        st.plotly_chart(fig_rate, use_container_width=True)
    
    st.markdown("### 👥 团队消耗分析")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig_team_stack = px.bar(
            data["team"], x="团队", y=["渠道消耗", "自运营消耗"],
            title="各团队消耗构成", barmode="stack",
            color_discrete_map={"渠道消耗": "#4A7BBC", "自运营消耗": "#7EC8E3"}
        )
        fig_team_stack.update_layout(yaxis_title="金额（元）", xaxis_title="", height=400)
        st.plotly_chart(fig_team_stack, use_container_width=True)
    
    with col2:
        fig_team_pie = px.pie(
            data["team"], values="合计", names="团队",
            title="团队消耗占比", hole=0.4,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig_team_pie.update_traces(textposition="outside", textinfo="percent+label")
        st.plotly_chart(fig_team_pie, use_container_width=True)
    
    st.markdown("### 📅 每日消耗趋势")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_cumsum = px.line(
            data["daily"], x="日期", y="累计消耗",
            title="累计消耗趋势", markers=True
        )
        fig_cumsum.update_traces(line=dict(color="#F5A623", width=3), marker=dict(size=8))
        fig_cumsum.update_layout(yaxis_title="累计消耗（元）", xaxis_title="日期", height=350)
        st.plotly_chart(fig_cumsum, use_container_width=True)
    
    with col2:
        avg_target = KPI_DATA["QTD消耗目标"] / 31
        daily_df = data["daily"].copy()
        daily_df["日均目标"] = avg_target
        
        fig_compare = go.Figure()
        fig_compare.add_trace(go.Bar(x=daily_df["日期"], y=daily_df["当日消耗"], name="当日消耗", marker_color="#4A90D9"))
        fig_compare.add_trace(go.Scatter(x=daily_df["日期"], y=daily_df["日均目标"], name="日均目标", mode="lines", line=dict(color="#E74C3C", width=2, dash="dash")))
        fig_compare.update_layout(title="每日消耗 vs 日均目标", yaxis_title="金额（元）", height=350)
        st.plotly_chart(fig_compare, use_container_width=True)

# ===========================================
# 页面3: 客户分析
# ===========================================
elif page == "👥 客户分析":
    
    st.markdown("### 👥 客户分析")
    
    tab1, tab2 = st.tabs(["🏙️ 京津区域TOP20", "🏔️ 山东区域TOP20"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            bj_top10 = data["bj_clients"].head(10)
            fig_bj = px.bar(
                bj_top10, y="客户名称", x="QTD消耗", orientation="h",
                title="京津区域TOP10客户", color="QTD消耗", color_continuous_scale="Oranges"
            )
            fig_bj.update_layout(xaxis_title="QTD消耗（元）", yaxis_title="", height=500, showlegend=False)
            st.plotly_chart(fig_bj, use_container_width=True)
        
        with col2:
            bj_others = data["bj_clients"].iloc[10:20]
            fig_bj2 = px.bar(
                bj_others, y="客户名称", x="QTD消耗", orientation="h",
                title="京津区域TOP11-20客户", color="QTD消耗", color_continuous_scale="Purples"
            )
            fig_bj2.update_layout(xaxis_title="QTD消耗（元）", yaxis_title="", height=500, showlegend=False)
            st.plotly_chart(fig_bj2, use_container_width=True)
        
        st.markdown("#### 京津区域TOP20客户明细")
        bj_table = data["bj_clients"].copy()
        bj_table["QTD消耗"] = bj_table["QTD消耗"].apply(lambda x: f"¥{x:,.0f}")
        bj_table["占比"] = bj_table["占比"].apply(lambda x: f"{x:.2%}")
        st.dataframe(bj_table, use_container_width=True, hide_index=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            sd_top10 = data["sd_clients"].head(10)
            fig_sd = px.bar(
                sd_top10, y="客户名称", x="QTD消耗", orientation="h",
                title="山东区域TOP10客户", color="QTD消耗", color_continuous_scale="Greens"
            )
            fig_sd.update_layout(xaxis_title="QTD消耗（元）", yaxis_title="", height=500, showlegend=False)
            st.plotly_chart(fig_sd, use_container_width=True)
        
        with col2:
            sd_others = data["sd_clients"].iloc[10:20]
            fig_sd2 = px.bar(
                sd_others, y="客户名称", x="QTD消耗", orientation="h",
                title="山东区域TOP11-20客户", color="QTD消耗", color_continuous_scale="Teal"
            )
            fig_sd2.update_layout(xaxis_title="QTD消耗（元）", yaxis_title="", height=500, showlegend=False)
            st.plotly_chart(fig_sd2, use_container_width=True)
        
        st.markdown("#### 山东区域TOP20客户明细")
        sd_table = data["sd_clients"].copy()
        sd_table["QTD消耗"] = sd_table["QTD消耗"].apply(lambda x: f"¥{x:,.0f}")
        sd_table["占比"] = sd_table["占比"].apply(lambda x: f"{x:.2%}")
        st.dataframe(sd_table, use_container_width=True, hide_index=True)
    
    st.markdown("### 🌍 两区域TOP客户对比")
    
    bj_top5 = data["bj_clients"].head(5).copy()
    bj_top5["区域"] = "京津"
    sd_top5 = data["sd_clients"].head(5).copy()
    sd_top5["区域"] = "山东"
    combined = pd.concat([bj_top5, sd_top5], ignore_index=True)
    
    fig_compare = px.bar(
        combined, x="客户名称", y="QTD消耗", color="区域",
        barmode="group", title="京津 vs 山东 TOP5客户对比",
        color_discrete_map={"京津": "#F5A623", "山东": "#27AE60"}
    )
    fig_compare.update_layout(yaxis_title="QTD消耗（元）", xaxis_title="客户名称", height=400)
    st.plotly_chart(fig_compare, use_container_width=True)

# ===========================================
# 页面4: 详细数据
# ===========================================
elif page == "📋 详细数据":
    
    st.markdown("### 📋 详细数据表")
    
    st.markdown("#### 一、核心KPI指标")
    kpi_list = [
        {"指标": "报告日期", "数值": KPI_DATA["报告日期"], "单位": "", "说明": "日报日期"},
        {"指标": "QTD消耗目标", "数值": f"¥{KPI_DATA['QTD消耗目标']:,.0f}", "单位": "元", "说明": "季度累计目标"},
        {"指标": "QTD当前进度", "数值": f"¥{KPI_DATA['QTD当前进度']:,.0f}", "单位": "元", "说明": "季度累计完成"},
        {"指标": "QTD完成率", "数值": f"{KPI_DATA['QTD完成率']:.2%}", "单位": "", "说明": "进度/目标"},
        {"指标": "季度时间进度", "数值": f"{KPI_DATA['季度时间进度']:.2%}", "单位": "", "说明": "已过天数/总天数"},
        {"指标": "年度时间进度", "数值": f"{KPI_DATA['年度时间进度']:.2%}", "单位": "", "说明": "已过年天数/总天数"},
        {"指标": "当日消耗", "数值": f"¥{KPI_DATA['当日消耗']:,.0f}", "单位": "元", "说明": "今日消耗金额"},
    ]
    st.dataframe(pd.DataFrame(kpi_list), use_container_width=True, hide_index=True)
    
    st.markdown("#### 二、区域业绩数据")
    st.dataframe(data["region"], use_container_width=True, hide_index=True)
    
    st.markdown("#### 三、团队消耗数据")
    st.dataframe(data["team"], use_container_width=True, hide_index=True)
    
    st.markdown("#### 四、行业QTD消耗数据")
    st.dataframe(data["industry"], use_container_width=True, hide_index=True)
    
    st.markdown("#### 五、京津区域TOP20客户")
    st.dataframe(data["bj_clients"], use_container_width=True, hide_index=True)
    
    st.markdown("#### 六、山东区域TOP20客户")
    st.dataframe(data["sd_clients"], use_container_width=True, hide_index=True)
    
    st.markdown("#### 七、本月每日消耗数据")
    st.dataframe(data["daily"], use_container_width=True, hide_index=True)

# ===========================================
# 页脚
# ===========================================
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray; font-size: 0.8rem;'>"
    "K4框架日报仪表盘 | 数据每日更新 | Streamlit Cloud部署"
    "</p>",
    unsafe_allow_html=True
)
