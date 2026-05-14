"""
K4框架日报仪表盘 - Streamlit Cloud部署版
==========================================
数据来源：data/ 目录下的CSV文件
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================
# 配置
# ============================================
st.set_page_config(
    page_title="K4框架日报仪表盘",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    /* 主标题样式 */
    .main-title {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1B3A5C;
        text-align: center;
        padding: 1rem 0;
    }
    
    /* KPI卡片样式 */
    .kpi-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        padding: 1.5rem;
        text-align: center;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .kpi-value {
        font-size: 2rem;
        font-weight: bold;
    }
    
    .kpi-label {
        font-size: 0.9rem;
        opacity: 0.9;
    }
    
    /* 区域完成率 */
    .rate-good { color: #27AE60; font-weight: bold; }
    .rate-warning { color: #F5A623; font-weight: bold; }
    
    /* Section标题 */
    .section-header {
        font-size: 1.3rem;
        font-weight: bold;
        color: #2E6DA4;
        padding: 0.5rem 0;
        border-bottom: 2px solid #4A90D9;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# 数据加载函数
# ============================================
@st.cache_data
def load_data():
    """加载所有数据文件"""
    data_path = Path("data")
    
    # KPI数据
    kpi_df = pd.read_csv(data_path / "kpi_data.csv")
    kpi_dict = dict(zip(kpi_df["指标"], kpi_df["数值"]))
    
    # 区域数据
    region_df = pd.read_csv(data_path / "region_data.csv")
    
    # 团队数据
    team_df = pd.read_csv(data_path / "team_data.csv")
    
    # 行业数据
    industry_df = pd.read_csv(data_path / "industry_data.csv")
    
    # 客户数据
    client_df = pd.read_csv(data_path / "client_data.csv")
    bj_clients = client_df[client_df["区域"] == "京津"].reset_index(drop=True)
    sd_clients = client_df[client_df["区域"] == "山东"].reset_index(drop=True)
    
    # 每日消耗数据
    daily_df = pd.read_csv(data_path / "daily_spend_data.csv")
    
    return {
        "kpi": kpi_dict,
        "region": region_df,
        "team": team_df,
        "industry": industry_df,
        "bj_clients": bj_clients,
        "sd_clients": sd_clients,
        "daily": daily_df
    }

# ============================================
# 侧边栏
# ============================================
with st.sidebar:
    st.title("📊 K4框架日报")
    st.markdown("---")
    
    # 数据日期
    data = load_data()
    st.info(f"📅 报告日期：{data['kpi']['报告日期']}")
    
    st.markdown("---")
    st.markdown("### 📂 数据概览")
    
    # 数据统计
    col1, col2 = st.columns(2)
    with col1:
        st.metric("区域数", 3)
    with col2:
        st.metric("客户数", 40)
    
    st.metric("行业数", 15)
    
    st.markdown("---")
    st.markdown("### 🔗 快捷导航")
    page = st.radio(
        "选择页面",
        ["📊 总览仪表盘", "📈 区域分析", "👥 客户分析", "📋 详细数据"]
    )

# ============================================
# 主页面
# ============================================

# 主标题
st.markdown('<p class="main-title">K4框架日报可视化仪表盘</p>', unsafe_allow_html=True)

# 报告日期
report_date = data["kpi"]["报告日期"]
st.markdown(f"<p style='text-align: center; color: gray;'>报告日期：{report_date}</p>", unsafe_allow_html=True)

# ===========================================
# 页面1: 总览仪表盘
# ===========================================
if page == "📊 总览仪表盘":
    
    # KPI卡片行
    st.markdown("### 📌 核心KPI指标")
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.markdown(f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #27AE60 0%, #2ECC71 100%);">
            <div class="kpi-value">{data['kpi']['QTD完成率']:.1%}</div>
            <div class="kpi-label">QTD完成率</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #2E6DA4 0%, #4A90D9 100%);">
            <div class="kpi-value">{data['kpi']['季度时间进度']:.1%}</div>
            <div class="kpi-label">季度时间进度</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #F5A623 0%, #F39C12 100%);">
            <div class="kpi-value">{data['kpi']['年度时间进度']:.1%}</div>
            <div class="kpi-label">年度时间进度</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #1B3A5C 0%, #2E6DA4 100%);">
            <div class="kpi-value">¥{data['kpi']['当日消耗']/1000:.0f}K</div>
            <div class="kpi-label">当日消耗</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown(f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #8E44AD 0%, #9B59B6 100%);">
            <div class="kpi-value">¥{data['kpi']['QTD当前进度']/10000:.1f}万</div>
            <div class="kpi-label">QTD进度</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # 图表行1：区域业绩 + 团队消耗
    st.markdown("### 📊 业绩概览")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 区域业绩柱状图
        fig_region = px.bar(
            data["region"],
            x="区域",
            y=["消耗目标", "当前进度"],
            barmode="group",
            title="区域业绩：消耗目标 vs 当前进度",
            color_discrete_map={"消耗目标": "#4A7BBC", "当前进度": "#F5A623"},
            text_auto=True
        )
        fig_region.update_layout(
            yaxis_title="金额（元）",
            xaxis_title="",
            legend_title="",
            height=400,
            font=dict(size=11)
        )
        st.plotly_chart(fig_region, use_container_width=True)
    
    with col2:
        # 团队消耗环形图
        fig_team_pie = px.pie(
            data["team"],
            values="合计",
            names="团队",
            title="团队消耗占比分布",
            hole=0.5,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig_team_pie.update_traces(
            textposition="outside",
            textinfo="percent+label"
        )
        fig_team_pie.update_layout(height=400, font=dict(size=11))
        st.plotly_chart(fig_team_pie, use_container_width=True)
    
    # 图表行2：行业TOP10 + 每日消耗趋势
    col1, col2 = st.columns(2)
    
    with col1:
        # 行业QTD条形图
        industry_top10 = data["industry"].head(10)
        fig_industry = px.bar(
            industry_top10,
            y="行业",
            x="QTD消耗",
            orientation="h",
            title="行业QTD消耗TOP10",
            color="QTD消耗",
            color_continuous_scale="Blues"
        )
        fig_industry.update_layout(
            xaxis_title="QTD消耗（元）",
            yaxis_title="",
            height=450,
            showlegend=False,
            font=dict(size=11)
        )
        fig_industry.update_traces(texttemplate="%{x:,.0f}", textposition="outside")
        st.plotly_chart(fig_industry, use_container_width=True)
    
    with col2:
        # 每日消耗柱状图
        fig_daily = px.bar(
            data["daily"],
            x="日期",
            y="当日消耗",
            title="本月每日消耗趋势",
            color="当日消耗",
            color_continuous_scale="Viridis"
        )
        fig_daily.update_layout(
            yaxis_title="当日消耗（元）",
            xaxis_title="日期",
            height=450,
            showlegend=False,
            font=dict(size=11)
        )
        fig_daily.update_traces(texttemplate="%{y:,.0f}", textposition="outside")
        st.plotly_chart(fig_daily, use_container_width=True)

# ===========================================
# 页面2: 区域分析
# ===========================================
elif page == "📈 区域分析":
    
    st.markdown("### 📊 区域业绩分析")
    
    # 区域完成率表格
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("#### 区域业绩概览")
        
        region_display = data["region"].copy()
        region_display["完成率"] = region_display["完成率"].apply(
            lambda x: f'<span class="rate-good">{x:.1%}</span>' if x >= 0.5 else f'<span class="rate-warning">{x:.1%}</span>'
        )
        region_display["消耗目标"] = region_display["消耗目标"].apply(lambda x: f"¥{x:,.0f}")
        region_display["当前进度"] = region_display["当前进度"].apply(lambda x: f"¥{x:,.0f}")
        
        st.markdown(region_display.to_html(index=False, escape=False), unsafe_allow_html=True)
    
    with col2:
        # 区域完成率雷达图
        fig_radar = go.Figure()
        
        for idx, row in data["region"].iterrows():
            fig_radar.add_trace(go.Scatterpolar(
                r=[row["完成率"], row["消耗目标"]/20000000, row["当前进度"]/10000000],
                theta=["完成率", "目标占比", "进度占比"],
                fill="toself",
                name=row["区域"],
                opacity=0.6
            ))
        
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
            showlegend=True,
            title="区域多维度对比",
            height=350
        )
        st.plotly_chart(fig_radar, use_container_width=True)
    
    # 团队消耗分析
    st.markdown("### 👥 团队消耗分析")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # 团队堆叠柱状图
        fig_team_stack = px.bar(
            data["team"],
            x="团队",
            y=["渠道消耗", "自运营消耗"],
            title="各团队消耗构成",
            barmode="stack",
            color_discrete_map={"渠道消耗": "#4A7BBC", "自运营消耗": "#7EC8E3"}
        )
        fig_team_stack.update_layout(
            yaxis_title="金额（元）",
            xaxis_title="",
            height=400,
            font=dict(size=11)
        )
        st.plotly_chart(fig_team_stack, use_container_width=True)
    
    with col2:
        # 团队渠道占比
        fig_channel = px.pie(
            data["team"],
            values="渠道消耗",
            names="团队",
            title="渠道消耗占比",
            hole=0.4,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig_channel.update_traces(textposition="outside", textinfo="percent+label")
        st.plotly_chart(fig_channel, use_container_width=True)
    
    with col3:
        # 团队自运营占比
        fig_direct = px.pie(
            data["team"],
            values="自运营消耗",
            names="团队",
            title="自运营消耗占比",
            hole=0.4,
            color_discrete_sequence=["#4A7BBC", "#F5A623", "#7EC8E3"]
        )
        fig_direct.update_traces(textposition="outside", textinfo="percent+label")
        st.plotly_chart(fig_direct, use_container_width=True)
    
    # 每日消耗分析
    st.markdown("### 📅 每日消耗趋势")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # 累计消耗趋势
        fig_cumsum = px.line(
            data["daily"],
            x="日期",
            y="累计消耗",
            title="累计消耗趋势",
            markers=True,
            line_shape="spline"
        )
        fig_cumsum.update_traces(
            line=dict(color="#F5A623", width=3),
            marker=dict(size=8)
        )
        fig_cumsum.update_layout(
            yaxis_title="累计消耗（元）",
            xaxis_title="日期",
            height=350,
            font=dict(size=11)
        )
        st.plotly_chart(fig_cumsum, use_container_width=True)
    
    with col2:
        # 日均目标对比
        avg_target = data["kpi"]["QTD消耗目标"] / 31
        data["daily"]["日均目标"] = avg_target
        
        fig_compare = go.Figure()
        fig_compare.add_trace(go.Bar(
            x=data["daily"]["日期"],
            y=data["daily"]["当日消耗"],
            name="当日消耗",
            marker_color="#4A90D9"
        ))
        fig_compare.add_trace(go.Scatter(
            x=data["daily"]["日期"],
            y=data["daily"]["日均目标"],
            name="日均目标",
            mode="lines",
            line=dict(color="#E74C3C", width=2, dash="dash")
        ))
        fig_compare.update_layout(
            title="每日消耗 vs 日均目标",
            yaxis_title="金额（元）",
            xaxis_title="日期",
            height=350,
            font=dict(size=11)
        )
        st.plotly_chart(fig_compare, use_container_width=True)

# ===========================================
# 页面3: 客户分析
# ===========================================
elif page == "👥 客户分析":
    
    st.markdown("### 👥 客户分析")
    
    # 标签页：京津 vs 山东
    tab1, tab2 = st.tabs(["🏙️ 京津区域TOP20", "🏔️ 山东区域TOP20"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            # 京津TOP10
            bj_top10 = data["bj_clients"].head(10)
            fig_bj = px.bar(
                bj_top10,
                y="客户名称",
                x="QTD消耗",
                orientation="h",
                title="京津区域TOP10客户",
                color="QTD消耗",
                color_continuous_scale="Oranges"
            )
            fig_bj.update_layout(
                xaxis_title="QTD消耗（元）",
                yaxis_title="",
                height=500,
                showlegend=False,
                font=dict(size=11)
            )
            fig_bj.update_traces(texttemplate="%{x:,.0f}", textposition="outside")
            st.plotly_chart(fig_bj, use_container_width=True)
        
        with col2:
            # 京津TOP11-20
            bj_others = data["bj_clients"].iloc[10:20]
            fig_bj2 = px.bar(
                bj_others,
                y="客户名称",
                x="QTD消耗",
                orientation="h",
                title="京津区域TOP11-20客户",
                color="QTD消耗",
                color_continuous_scale="Purples"
            )
            fig_bj2.update_layout(
                xaxis_title="QTD消耗（元）",
                yaxis_title="",
                height=500,
                showlegend=False,
                font=dict(size=11)
            )
            fig_bj2.update_traces(texttemplate="%{x:,.0f}", textposition="outside")
            st.plotly_chart(fig_bj2, use_container_width=True)
        
        # 京津客户表格
        st.markdown("#### 京津区域TOP20客户明细")
        bj_table = data["bj_clients"].copy()
        bj_table["QTD消耗"] = bj_table["QTD消耗"].apply(lambda x: f"¥{x:,.0f}")
        bj_table["占比"] = bj_table["占比"].apply(lambda x: f"{x:.2%}")
        st.dataframe(bj_table, use_container_width=True, hide_index=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            # 山东TOP10
            sd_top10 = data["sd_clients"].head(10)
            fig_sd = px.bar(
                sd_top10,
                y="客户名称",
                x="QTD消耗",
                orientation="h",
                title="山东区域TOP10客户",
                color="QTD消耗",
                color_continuous_scale="Greens"
            )
            fig_sd.update_layout(
                xaxis_title="QTD消耗（元）",
                yaxis_title="",
                height=500,
                showlegend=False,
                font=dict(size=11)
            )
            fig_sd.update_traces(texttemplate="%{x:,.0f}", textposition="outside")
            st.plotly_chart(fig_sd, use_container_width=True)
        
        with col2:
            # 山东TOP11-20
            sd_others = data["sd_clients"].iloc[10:20]
            fig_sd2 = px.bar(
                sd_others,
                y="客户名称",
                x="QTD消耗",
                orientation="h",
                title="山东区域TOP11-20客户",
                color="QTD消耗",
                color_continuous_scale="Teal"
            )
            fig_sd2.update_layout(
                xaxis_title="QTD消耗（元）",
                yaxis_title="",
                height=500,
                showlegend=False,
                font=dict(size=11)
            )
            fig_sd2.update_traces(texttemplate="%{x:,.0f}", textposition="outside")
            st.plotly_chart(fig_sd2, use_container_width=True)
        
        # 山东客户表格
        st.markdown("#### 山东区域TOP20客户明细")
        sd_table = data["sd_clients"].copy()
        sd_table["QTD消耗"] = sd_table["QTD消耗"].apply(lambda x: f"¥{x:,.0f}")
        sd_table["占比"] = sd_table["占比"].apply(lambda x: f"{x:.2%}")
        st.dataframe(sd_table, use_container_width=True, hide_index=True)
    
    # 两区域对比
    st.markdown("### 🌍 两区域TOP客户对比")
    
    # 合并两区域TOP5
    bj_top5 = data["bj_clients"].head(5).copy()
    bj_top5["区域"] = "京津"
    sd_top5 = data["sd_clients"].head(5).copy()
    sd_top5["区域"] = "山东"
    
    combined = pd.concat([bj_top5, sd_top5], ignore_index=True)
    
    fig_compare = px.bar(
        combined,
        x="客户名称",
        y="QTD消耗",
        color="区域",
        barmode="group",
        title="京津 vs 山东 TOP5客户对比",
        color_discrete_map={"京津": "#F5A623", "山东": "#27AE60"}
    )
    fig_compare.update_layout(
        yaxis_title="QTD消耗（元）",
        xaxis_title="客户名称",
        height=400,
        font=dict(size=11)
    )
    st.plotly_chart(fig_compare, use_container_width=True)

# ===========================================
# 页面4: 详细数据
# ===========================================
elif page == "📋 详细数据":
    
    st.markdown("### 📋 详细数据表")
    
    # KPI明细
    st.markdown("#### 一、核心KPI指标")
    kpi_display = pd.read_csv("data/kpi_data.csv")
    kpi_display["数值"] = kpi_display.apply(
        lambda row: f"{row['数值']:.2%}" if isinstance(row['数值'], float) and row['数值'] < 1 
        else f"¥{row['数值']:,.0f}" if row['单位'] == '元' else str(row['数值']),
        axis=1
    )
    st.dataframe(kpi_display, use_container_width=True, hide_index=True)
    
    # 区域数据
    st.markdown("#### 二、区域业绩数据")
    st.dataframe(data["region"], use_container_width=True, hide_index=True)
    
    # 团队数据
    st.markdown("#### 三、团队消耗数据")
    st.dataframe(data["team"], use_container_width=True, hide_index=True)
    
    # 行业数据
    st.markdown("#### 四、行业QTD消耗数据")
    st.dataframe(data["industry"], use_container_width=True, hide_index=True)
    
    # 客户数据
    st.markdown("#### 五、京津区域TOP20客户")
    st.dataframe(data["bj_clients"], use_container_width=True, hide_index=True)
    
    st.markdown("#### 六、山东区域TOP20客户")
    st.dataframe(data["sd_clients"], use_container_width=True, hide_index=True)
    
    # 每日消耗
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
