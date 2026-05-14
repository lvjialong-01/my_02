"""
K4框架日报仪表盘 - 简化版（推荐使用）
======================================
数据更新：只需修改 daily_config.py 文件即可
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import datetime

# 导入每日配置
from daily_config import (
    DAILY_UPDATE, KPI_DATA, REGION_DATA, TEAM_DATA,
    INDUSTRY_DATA, BJ_CLIENT_DATA, SD_CLIENT_DATA, DAILY_DATA
)

# ============================================
# 配置
# ============================================
st.set_page_config(
    page_title=f"K4日报 | {KPI_DATA['报告日期']}",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
    .main-title {
        font-size: 2.2rem;
        font-weight: bold;
        color: #1B3A5C;
        text-align: center;
        padding: 0.5rem 0;
    }
    .kpi-card {
        border-radius: 12px;
        padding: 1.2rem 1rem;
        text-align: center;
        color: white;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }
    .kpi-value { font-size: 1.6rem; font-weight: bold; }
    .kpi-label { font-size: 0.8rem; opacity: 0.9; margin-top: 0.3rem; }
    .stMetric { background: transparent !important; }
</style>
""", unsafe_allow_html=True)

# ============================================
# 数据转换
# ============================================
@st.cache_data
def get_dataframes():
    return {
        "region": pd.DataFrame(REGION_DATA),
        "team": pd.DataFrame(TEAM_DATA),
        "industry": pd.DataFrame(INDUSTRY_DATA),
        "bj": pd.DataFrame(BJ_CLIENT_DATA),
        "sd": pd.DataFrame(SD_CLIENT_DATA),
        "daily": pd.DataFrame(DAILY_DATA),
    }

data = get_dataframes()

# ============================================
# 侧边栏
# ============================================
with st.sidebar:
    st.title("📊 K4日报")
    st.markdown("---")
    st.info(f"📅 {KPI_DATA['报告日期']}")
    st.markdown("---")
    st.markdown("### 📂 快速查看")
    page = st.radio("",
        ["📊 总览", "📈 区域", "👥 客户", "📋 数据表"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    st.markdown("### 🔧 数据更新")
    st.caption("编辑 `daily_config.py` 更新数据")

# ============================================
# 主页面
# ============================================
st.markdown(f'<p class="main-title">K4框架日报 · {KPI_DATA["报告日期"]}</p>', unsafe_allow_html=True)

# ===========================================
# 📊 总览页面
# ===========================================
if page == "📊 总览":
    
    # KPI卡片
    st.markdown("### 📌 核心指标")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    kpi_cards = [
        (col1, f"{KPI_DATA['QTD完成率']:.1%}", "QTD完成率", "#27AE60"),
        (col2, f"{KPI_DATA['季度时间进度']:.1%}", "季度进度", "#2E6DA4"),
        (col3, f"{KPI_DATA['年度时间进度']:.1%}", "年度进度", "#F5A623"),
        (col4, f"¥{KPI_DATA['当日消耗']/1000:.0f}K", "当日消耗", "#1B3A5C"),
        (col5, f"¥{KPI_DATA['QTD当前进度']/10000:.1f}万", "QTD进度", "#8E44AD"),
    ]
    
    for col, value, label, color in kpi_cards:
        with col:
            st.markdown(f"""
            <div class="kpi-card" style="background: linear-gradient(135deg, {color}, {color}cc);">
                <div class="kpi-value">{value}</div>
                <div class="kpi-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 区域业绩 + 团队占比
    col1, col2 = st.columns(2)
    
    with col1:
        fig1 = px.bar(
            data["region"], x="区域", y=["消耗目标", "当前进度"],
            barmode="group", title="🏢 区域业绩",
            color_discrete_map={"消耗目标": "#4A7BBC", "当前进度": "#F5A623"},
            text_auto=True
        )
        fig1.update_layout(height=380, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        fig2 = px.pie(
            data["team"], values="合计", names="团队",
            title="👥 团队消耗占比", hole=0.5,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig2.update_traces(textposition="outside", textinfo="percent+label")
        fig2.update_layout(height=380, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig2, use_container_width=True)
    
    # 行业TOP10 + 每日消耗
    col1, col2 = st.columns(2)
    
    with col1:
        fig3 = px.bar(
            data["industry"].head(10), y="行业", x="QTD消耗",
            orientation="h", title="🏭 行业QTD TOP10",
            color="QTD消耗", color_continuous_scale="Blues"
        )
        fig3.update_layout(height=400, showlegend=False, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        fig4 = px.bar(
            data["daily"], x="日期", y="当日消耗",
            title="📅 每日消耗趋势",
            color="当日消耗", color_continuous_scale="Viridis"
        )
        fig4.update_layout(height=400, showlegend=False, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig4, use_container_width=True)

# ===========================================
# 📈 区域分析
# ===========================================
elif page == "📈 区域":
    
    st.markdown("### 🏢 区域业绩分析")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        # 完成率对比
        fig1 = px.bar(
            data["region"], x="区域", y="完成率",
            title="📊 各区域完成率",
            color="完成率", color_continuous_scale=["#E74C3C", "#F5A623", "#27AE60"],
            text_auto=True
        )
        fig1.update_layout(yaxis_title="完成率", showlegend=False)
        fig1.update_traces(texttemplate="%{y:.1%}")
        st.plotly_chart(fig1, use_container_width=True)
    
    with col2:
        # 进度对比
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            x=data["region"]["区域"], y=data["region"]["消耗目标"],
            name="目标", marker_color="#4A7BBC"
        ))
        fig2.add_trace(go.Bar(
            x=data["region"]["区域"], y=data["region"]["当前进度"],
            name="进度", marker_color="#27AE60"
        ))
        fig2.update_layout(title="目标 vs 进度", barmode="group", yaxis_title="金额")
        st.plotly_chart(fig2, use_container_width=True)
    
    st.markdown("### 👥 团队消耗构成")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        fig3 = px.bar(
            data["team"], x="团队", y=["渠道消耗", "自运营消耗"],
            title="📊 团队消耗构成（渠道 vs 自运营）",
            barmode="stack",
            color_discrete_map={"渠道消耗": "#4A7BBC", "自运营消耗": "#7EC8E3"}
        )
        fig3.update_layout(yaxis_title="金额")
        st.plotly_chart(fig3, use_container_width=True)
    
    with col2:
        # 渠道占比
        fig4 = px.pie(
            data["team"], values="渠道消耗", names="团队",
            title="📊 渠道消耗占比", hole=0.4,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig4.update_traces(textinfo="percent")
        st.plotly_chart(fig4, use_container_width=True)
    
    st.markdown("### 📅 每日消耗分析")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 累计趋势
        fig5 = px.line(
            data["daily"], x="日期", y="累计消耗",
            title="📈 累计消耗趋势", markers=True
        )
        fig5.update_traces(line_color="#F5A623", line_width=3)
        st.plotly_chart(fig5, use_container_width=True)
    
    with col2:
        # 日均目标对比
        daily_df = data["daily"].copy()
        daily_df["日均目标"] = KPI_DATA["QTD消耗目标"] / 91
        
        fig6 = go.Figure()
        fig6.add_trace(go.Bar(x=daily_df["日期"], y=daily_df["当日消耗"], name="当日消耗", marker_color="#4A90D9"))
        fig6.add_trace(go.Scatter(x=daily_df["日期"], y=daily_df["日均目标"], name="日均目标", mode="lines", line=dict(color="#E74C3C", dash="dash")))
        fig6.update_layout(title="📊 每日消耗 vs 日均目标")
        st.plotly_chart(fig6, use_container_width=True)

# ===========================================
# 👥 客户分析
# ===========================================
elif page == "👥 客户":
    
    st.markdown("### 👥 客户分析")
    
    tab1, tab2 = st.tabs(["🏙️ 京津区域", "🏔️ 山东区域"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            fig1 = px.bar(
                data["bj"].head(10), y="name", x="qtd",
                orientation="h", title="京津 TOP10",
                color="qtd", color_continuous_scale="Oranges"
            )
            fig1.update_layout(yaxis_title="", xaxis_title="QTD消耗", height=450, showlegend=False)
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            fig2 = px.bar(
                data["bj"].iloc[10:20], y="name", x="qtd",
                orientation="h", title="京津 TOP11-20",
                color="qtd", color_continuous_scale="Purples"
            )
            fig2.update_layout(yaxis_title="", xaxis_title="QTD消耗", height=450, showlegend=False)
            st.plotly_chart(fig2, use_container_width=True)
        
        # 表格
        st.markdown("#### 📋 京津TOP20明细")
        bj_display = data["bj"].copy()
        bj_display.columns = ["排名", "客户名称", "QTD消耗", "占比"]
        bj_display["QTD消耗"] = bj_display["QTD消耗"].apply(lambda x: f"¥{x:,.0f}")
        bj_display["占比"] = bj_display["占比"].apply(lambda x: f"{x:.2%}")
        st.dataframe(bj_display, use_container_width=True, hide_index=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            fig3 = px.bar(
                data["sd"].head(10), y="name", x="qtd",
                orientation="h", title="山东 TOP10",
                color="qtd", color_continuous_scale="Greens"
            )
            fig3.update_layout(yaxis_title="", xaxis_title="QTD消耗", height=450, showlegend=False)
            st.plotly_chart(fig3, use_container_width=True)
        
        with col2:
            fig4 = px.bar(
                data["sd"].iloc[10:20], y="name", x="qtd",
                orientation="h", title="山东 TOP11-20",
                color="qtd", color_continuous_scale="Teal"
            )
            fig4.update_layout(yaxis_title="", xaxis_title="QTD消耗", height=450, showlegend=False)
            st.plotly_chart(fig4, use_container_width=True)
        
        # 表格
        st.markdown("#### 📋 山东TOP20明细")
        sd_display = data["sd"].copy()
        sd_display.columns = ["排名", "客户名称", "QTD消耗", "占比"]
        sd_display["QTD消耗"] = sd_display["QTD消耗"].apply(lambda x: f"¥{x:,.0f}")
        sd_display["占比"] = sd_display["占比"].apply(lambda x: f"{x:.2%}")
        st.dataframe(sd_display, use_container_width=True, hide_index=True)
    
    # 两区域对比
    st.markdown("### 🌍 两区域TOP5对比")
    
    bj_top5 = data["bj"].head(5).copy()
    bj_top5["区域"] = "京津"
    sd_top5 = data["sd"].head(5).copy()
    sd_top5["区域"] = "山东"
    combined = pd.concat([bj_top5, sd_top5])
    
    fig5 = px.bar(
        combined, x="name", y="qtd", color="区域",
        barmode="group", title="京津 vs 山东 TOP5客户",
        color_discrete_map={"京津": "#F5A623", "山东": "#27AE60"}
    )
    fig5.update_layout(yaxis_title="QTD消耗", xaxis_title="客户")
    st.plotly_chart(fig5, use_container_width=True)

# ===========================================
# 📋 数据表
# ===========================================
elif page == "📋 数据表":
    
    st.markdown("### 📋 详细数据")
    
    # KPI
    st.markdown("#### 一、核心指标")
    kpi_list = [
        {"指标": "报告日期", "数值": KPI_DATA["报告日期"]},
        {"指标": "QTD消耗目标", "数值": f"¥{KPI_DATA['QTD消耗目标']:,.0f}"},
        {"指标": "QTD当前进度", "数值": f"¥{KPI_DATA['QTD当前进度']:,.0f}"},
        {"指标": "QTD完成率", "数值": f"{KPI_DATA['QTD完成率']:.2%}"},
        {"指标": "季度时间进度", "数值": f"{KPI_DATA['季度时间进度']:.2%}"},
        {"指标": "年度时间进度", "数值": f"{KPI_DATA['年度时间进度']:.2%}"},
        {"指标": "当日消耗", "数值": f"¥{KPI_DATA['当日消耗']:,.0f}"},
    ]
    st.dataframe(pd.DataFrame(kpi_list), use_container_width=True, hide_index=True)
    
    # 区域
    st.markdown("#### 二、区域业绩")
    st.dataframe(data["region"], use_container_width=True, hide_index=True)
    
    # 团队
    st.markdown("#### 三、团队消耗")
    st.dataframe(data["team"], use_container_width=True, hide_index=True)
    
    # 行业
    st.markdown("#### 四、行业消耗")
    st.dataframe(data["industry"], use_container_width=True, hide_index=True)
    
    # 每日
    st.markdown("#### 五、每日消耗")
    st.dataframe(data["daily"], use_container_width=True, hide_index=True)
    
    # 京津客户
    st.markdown("#### 六、京津TOP20")
    st.dataframe(data["bj"], use_container_width=True, hide_index=True)
    
    # 山东客户
    st.markdown("#### 七、山东TOP20")
    st.dataframe(data["sd"], use_container_width=True, hide_index=True)

# 页脚
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray; font-size: 0.8rem;'>"
    "K4框架日报仪表盘 | 更新配置：daily_config.py"
    "</p>",
    unsafe_allow_html=True
)
