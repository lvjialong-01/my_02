# K4框架日报仪表盘 - Streamlit Cloud部署版

## 📁 项目结构

```
k4_dashboard/
├── app.py              # Streamlit主应用（CSV数据版）
├── app_embedded.py      # Streamlit主应用（内嵌数据版）⭐推荐
├── requirements.txt    # Python依赖
├── README.md          # 说明文档
└── data/             # 数据文件夹（CSV数据版使用）
    ├── kpi_data.csv
    ├── region_data.csv
    ├── team_data.csv
    ├── industry_data.csv
    ├── client_data.csv
    └── daily_spend_data.csv
```

## 🚀 Streamlit Cloud部署步骤

### 方法一：从GitHub部署（推荐）

1. **创建GitHub仓库**
   - 将整个 `k4_dashboard` 文件夹上传到GitHub仓库
   - 或者直接在GitHub上创建仓库，然后推送代码

2. **部署到Streamlit Cloud**
   - 访问 [share.streamlit.io](https://share.streamlit.io)
   - 使用GitHub账号登录
   - 点击 "New app"
   - 选择你的GitHub仓库
   - 设置：
     - Repository: 你的仓库名
     - Branch: main
     - Main file path: `app.py`
   - 点击 "Deploy!"

3. **上传数据文件**
   - 由于Streamlit Cloud的文件系统是只读的，数据文件需要特殊处理
   - **推荐方案**：将数据文件内容硬编码到Python代码中
   - 或者使用Git LFS存储大文件

### 方法二：修改为内嵌数据（推荐用于Cloud部署）

如果部署到Streamlit Cloud，建议将CSV数据直接嵌入代码中：

```python
# 在app.py开头添加数据字典
DATA = {
    "kpi": [...],
    "region": [...],
    # ...
}
```

## 📊 数据更新方法

### 方法1：手动更新CSV文件
直接修改 `data/` 目录下的CSV文件，然后重新部署。

### 方法2：通过Web界面更新
在Streamlit应用中添加数据编辑功能（可保存到数据库）。

### 方法3：连接数据库
- 添加PostgreSQL/MySQL连接
- 从数据库读取数据
- 实现真正的实时数据更新

## 🎨 页面说明

| 页面 | 内容 |
|------|------|
| 📊 总览仪表盘 | KPI卡片 + 区域业绩图 + 行业TOP10 + 每日消耗趋势 |
| 📈 区域分析 | 区域完成率 + 团队消耗分析 + 每日趋势对比 |
| 👥 客户分析 | 京津/山东TOP20条形图 + 两区域对比 |
| 📋 详细数据 | 所有数据的表格展示 |

## 🔧 本地运行

```bash
# 安装依赖
pip install -r requirements.txt

# 运行应用
streamlit run app.py

# 或者指定端口
streamlit run app.py --server.port 8501
```

## 📝 数据格式说明

### kpi_data.csv
| 字段 | 类型 | 说明 |
|------|------|------|
| 指标 | string | 指标名称 |
| 数值 | number | 指标值（百分比用小数表示） |
| 单位 | string | 元/无 |
| 说明 | string | 备注 |

### region_data.csv
| 字段 | 类型 | 说明 |
|------|------|------|
| 区域 | string | 区域名称 |
| 消耗目标 | number | 季度消耗目标 |
| 当前进度 | number | 累计消耗 |
| 完成率 | number | 完成百分比 |

### team_data.csv
| 字段 | 类型 | 说明 |
|------|------|------|
| 团队 | string | 团队名称 |
| 渠道消耗 | number | 渠道消耗金额 |
| 自运营消耗 | number | 自运营消耗金额 |
| 合计 | number | 总计 |

### industry_data.csv
| 字段 | 类型 | 说明 |
|------|------|------|
| 行业 | string | 行业名称 |
| QTD消耗 | number | QTD累计消耗 |
| 占比 | number | 占比百分比 |

### client_data.csv
| 字段 | 类型 | 说明 |
|------|------|------|
| 排名 | number | 客户排名 |
| 客户名称 | string | 客户名称 |
| QTD消耗 | number | QTD消耗金额 |
| 占比 | number | 占比百分比 |
| 区域 | string | 所属区域（京津/山东）|

### daily_spend_data.csv
| 字段 | 类型 | 说明 |
|------|------|------|
| 日期 | string | 日期（如5/1） |
| 当日消耗 | number | 当日消耗金额 |
| 累计消耗 | number | 累计消耗金额 |
| 距日均目标 | number | 距日均目标的差距 |

## 🌐 Streamlit Cloud注意事项

1. **文件系统限制**
   - Streamlit Cloud的文件系统是只读的
   - 不能写入本地文件
   - 如需持久化存储，使用云数据库

2. **数据更新**
   - 静态数据：更新CSV后重新部署
   - 动态数据：连接外部API或数据库

3. **免费额度**
   - Streamlit Cloud免费版有使用限制
   - 适合个人项目和小团队使用

4. **自定义域名**
   - 可绑定自定义域名
   - 需要升级到付费版本

## 📜 License

MIT License
