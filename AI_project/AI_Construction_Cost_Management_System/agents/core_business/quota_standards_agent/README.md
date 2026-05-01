# 定额规范智能体 (Quota Standards Agent)

## 功能概述
定额规范智能体是造价咨询企业AI业务管理系统的第一个核心模块，专门负责处理各地定额查询、计价规范解读、子目查询、换算系数计算、清单规范解读以及政策新规答疑等功能。

## 主要功能

### 1. 各地定额查询
- 支持查询不同地区、不同工程类型的定额数据
- 包含人工费、材料费、机械费等详细费用组成
- 实时更新定额数据

### 2. 计价规范查询
- 提供建筑工程、安装工程、市政工程等各类计价规范
- 引用国家标准规范
- 支持规范解读说明

### 3. 子目查询
- 详细的工程子目清单
- 包含编码、名称、单位、单价等信息
- 支持按主项分类查询

### 4. 换算系数计算
- 地区系数调整
- 季节系数调整
- 难度系数调整

### 5. 清单规范解读
- 自动解析工程量清单内容
- 提取关键信息（工程量、单位、单价、合价）
- 生成专业解读说明

### 6. 政策新规答疑
- 最新造价政策更新
- 法规解读与答疑
- 关键字智能搜索

## API接口

### 主要函数接口
- `query_quota_api(region, project_type)` - 查询定额
- `query_pricing_standards_api(standard_type)` - 查询计价规范
- `query_sub_items_api(main_item)` - 子目查询
- `get_conversion_factor_api(factor_type, factor_name)` - 获取换算系数
- `interpret_list_api(content)` - 清单解读
- `policy_qa_api(question)` - 政策问答
- `smart_answer_api(question)` - 智能问答

## 使用方法

### 1. 本地测试
```bash
cd agents/core_business/quota_standards_agent
python quota_standards_agent.py
```

### 2. Dify集成
将此脚本作为工具集成到Dify应用中，通过API接口调用各项功能。

### 3. 数据更新
- 修改 `quota_data` 字典更新定额数据
- 更新 `conversion_factors` 调整换算系数
- 添加新政策到 `policy_updates` 列表

## 技术栈
- Python 3.7+
- requests (用于外部数据获取)
- json (数据格式化)
- re (正则表达式解析)

## 依赖安装
```bash
pip install -r requirements.txt
```

## 扩展计划
- 接入外部定额数据库
- 集成更多地区数据
- 添加实时政策更新推送
- 支持自定义定额模板

## 注意事项
- 当前使用示例数据，实际部署时需要接入真实数据源
- 政策信息需要定期更新
- 支持中文查询和响应