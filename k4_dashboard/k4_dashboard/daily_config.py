"""
K4框架日报 - 每日数据更新配置
===============================
只需修改下方 【每日更新区域】 的数据，然后保存文件即可。
部署后访问 Streamlit Cloud 查看更新后的仪表盘。
"""

# ============================================
# 📅 每日更新区域（每天只需修改这里）
# ============================================

DAILY_UPDATE = {
    # 报告日期（格式：年/月/日）
    "report_date": "2026/5/13",
    
    # 当日消耗金额（元）
    "daily_spend": 523000,
    
    # QTD累计消耗金额（元）
    "qtd_total": 16606108,
    
    # QTD消耗目标（元）- 季度目标，通常不变
    "qtd_target": 33000000,
    
    # 当日是本年第几天
    "day_of_year": 133,
    
    # 当日是本季度第几天
    "day_of_quarter": 42,
    
    # 本季度总天数（Q2=91天）
    "quarter_days": 91,
    
    # 本年总天数（2026=365天）
    "year_days": 365,
}

# ============================================
# 📊 京津TOP20客户QTD消耗（按需更新）
# ============================================

BJ_CLIENTS = [
    {"rank": 1, "name": "维尔口腔", "qtd": 1324323},
    {"rank": 2, "name": "中豪科技", "qtd": 534951},
    {"rank": 3, "name": "达美乐比萨", "qtd": 522335},
    {"rank": 4, "name": "旷智信息", "qtd": 473805},
    {"rank": 5, "name": "博德展览", "qtd": 377668},
    {"rank": 6, "name": "美莱医疗", "qtd": 356000},
    {"rank": 7, "name": "瑞尔齿科", "qtd": 312000},
    {"rank": 8, "name": "和睦家", "qtd": 298000},
    {"rank": 9, "name": "新东方", "qtd": 276000},
    {"rank": 10, "name": "好未来", "qtd": 254000},
    {"rank": 11, "name": "链家", "qtd": 238000},
    {"rank": 12, "name": "瓜子二手车", "qtd": 215000},
    {"rank": 13, "name": "途牛旅游", "qtd": 198000},
    {"rank": 14, "name": "美团到店", "qtd": 185000},
    {"rank": 15, "name": "大众点评", "qtd": 172000},
    {"rank": 16, "name": "58同城", "qtd": 158000},
    {"rank": 17, "name": "马蜂窝", "qtd": 142000},
    {"rank": 18, "name": "小猪民宿", "qtd": 128000},
    {"rank": 19, "name": "春雨医生", "qtd": 115000},
    {"rank": 20, "name": "微医", "qtd": 98000},
]

# ============================================
# 🏔️ 山东TOP20客户QTD消耗（按需更新）
# ============================================

SD_CLIENTS = [
    {"rank": 1, "name": "齐鲁医院", "qtd": 856000},
    {"rank": 2, "name": "银座商城", "qtd": 623000},
    {"rank": 3, "name": "鲁商集团", "qtd": 512000},
    {"rank": 4, "name": "浪潮集团", "qtd": 487000},
    {"rank": 5, "name": "银座家居", "qtd": 423000},
    {"rank": 6, "name": "山东航空", "qtd": 398000},
    {"rank": 7, "name": "银座餐饮", "qtd": 376000},
    {"rank": 8, "name": "力诺瑞特", "qtd": 345000},
    {"rank": 9, "name": "九阳电器", "qtd": 312000},
    {"rank": 10, "name": "韩都衣舍", "qtd": 298000},
    {"rank": 11, "name": "银座集团", "qtd": 276000},
    {"rank": 12, "name": "银座汽车", "qtd": 254000},
    {"rank": 13, "name": "海尔智家", "qtd": 238000},
    {"rank": 14, "name": "海信电器", "qtd": 215000},
    {"rank": 15, "name": "青岛啤酒", "qtd": 198000},
    {"rank": 16, "name": "歌尔声学", "qtd": 185000},
    {"rank": 17, "name": "潍柴动力", "qtd": 172000},
    {"rank": 18, "name": "玲珑轮胎", "qtd": 158000},
    {"rank": 19, "name": "魏桥纺织", "qtd": 142000},
    {"rank": 20, "name": "太阳纸业", "qtd": 128000},
]


# ============================================
# ⚙️ 自动计算（无需修改）
# ============================================

# 计算完成率
qtd_rate = DAILY_UPDATE["qtd_total"] / DAILY_UPDATE["qtd_target"] if DAILY_UPDATE["qtd_target"] > 0 else 0
quarter_rate = DAILY_UPDATE["day_of_quarter"] / DAILY_UPDATE["quarter_days"]
year_rate = DAILY_UPDATE["day_of_year"] / DAILY_UPDATE["year_days"]

# 日均目标
daily_target = DAILY_UPDATE["qtd_target"] / DAILY_UPDATE["quarter_days"]

# 京津QTD合计
bj_total = sum(c["qtd"] for c in BJ_CLIENTS)

# 山东QTD合计
sd_total = sum(c["qtd"] for c in SD_CLIENTS)

# 构建最终KPI数据
KPI_DATA = {
    "报告日期": DAILY_UPDATE["report_date"],
    "QTD消耗目标": DAILY_UPDATE["qtd_target"],
    "QTD当前进度": DAILY_UPDATE["qtd_total"],
    "QTD完成率": round(qtd_rate, 4),
    "季度时间进度": round(quarter_rate, 4),
    "年度时间进度": round(year_rate, 4),
    "当日消耗": DAILY_UPDATE["daily_spend"],
}

# 构建最终客户数据（带占比）
def add_ratio(clients, total):
    return [
        {**c, "ratio": round(c["qtd"] / total, 4) if total > 0 else 0}
        for c in clients
    ]

BJ_CLIENT_DATA = add_ratio(BJ_CLIENTS, bj_total)
SD_CLIENT_DATA = add_ratio(SD_CLIENTS, sd_total)

# 固定数据
REGION_DATA = [
    {"区域": "京津", "消耗目标": 18000000, "当前进度": int(bj_total), "完成率": round(bj_total / 18000000, 4)},
    {"区域": "山东", "消耗目标": 15000000, "当前进度": int(sd_total), "完成率": round(sd_total / 15000000, 4)},
    {"区域": "总服务", "消耗目标": DAILY_UPDATE["qtd_target"], "当前进度": DAILY_UPDATE["qtd_total"], "完成率": round(qtd_rate, 4)},
]

TEAM_DATA = [
    {"团队": "综合营销", "渠道消耗": 1189068, "自运营消耗": 1169068, "合计": 2358136},
    {"团队": "北京NKA", "渠道消耗": 6464494, "自运营消耗": 4692854, "合计": 11157348},
    {"团队": "山东NKA", "渠道消耗": 7318977, "自运营消耗": 7435977, "合计": 14754954},
]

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

# 生成每日数据（示例）
import datetime

def generate_daily_data():
    daily_list = []
    cumulative = 0
    base_day = 1
    base_date = datetime.date(2026, 5, base_day)
    
    for i in range(13):
        current_date = base_date + datetime.timedelta(days=i)
        daily_amount = 480000 + (i % 5) * 10000 + 20000
        cumulative += daily_amount
        daily_list.append({
            "日期": current_date.strftime("%m/%d")[1:],  # 5/1, 5/2, ...
            "当日消耗": daily_amount,
            "累计消耗": cumulative,
            "距日均目标": int(daily_target - daily_amount) if daily_target > daily_amount else 0,
        })
    
    return daily_list

DAILY_DATA = generate_daily_data()
