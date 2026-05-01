# 定额规范智能体 Dify部署指南

## 概述
本指南将帮助你将定额规范智能体部署到Dify平台。

## 前置准备
1. 确保Python 3.7+ 已安装
2. 安装依赖：`pip install -r requirements.txt`
3. 测试脚本：`python quota_standards_agent.py`

## Dify部署步骤

### 步骤1：创建应用
1. 登录 [Dify平台](https://dify.ai)
2. 点击"创建应用"
3. 选择"自定义工具应用"
4. 应用名称：`定额规范智能体`
5. 描述：`专业的造价咨询定额规范查询系统`

### 步骤2：配置工具
1. 在应用编辑页面，点击"添加工具"
2. 选择"代码执行器"或"自定义代码"
3. 上传脚本文件：`quota_standards_agent.py`
4. 配置以下函数接口：

#### 工具配置详情

**query_quota_api**
- 描述：查询各地定额数据
- 参数：
  - region (string): 地区名称
  - project_type (string): 工程类型

**query_pricing_standards_api**
- 描述：查询计价规范
- 参数：
  - standard_type (string): 规范类型

**query_sub_items_api**
- 描述：查询工程子目
- 参数：
  - main_item (string): 主项名称

**get_conversion_factor_api**
- 描述：获取换算系数
- 参数：
  - factor_type (string): 系数类型
  - factor_name (string): 具体名称

**interpret_list_api**
- 描述：解读工程量清单
- 参数：
  - content (string): 清单文本

**policy_qa_api**
- 描述：政策法规问答
- 参数：
  - question (string): 问题关键词

**smart_answer_api**
- 描述：智能问答
- 参数：
  - question (string): 自然语言问题

### 步骤3：设置提示词
复制以下系统提示词：

```
你是专业的造价咨询定额规范智能体，负责回答各类定额、规范、政策相关问题。

你具备以下能力：
1. 查询各地建设工程定额数据
2. 解释各类计价规范标准
3. 提供详细的工程子目信息
4. 计算各种换算系数
5. 解读工程量清单内容
6. 解答政策法规相关问题

请用专业、准确、易懂的方式回答用户问题。

工具调用规则：
- 如果用户询问定额信息，调用 query_quota_api
- 如果用户询问规范标准，调用 query_pricing_standards_api
- 如果用户询问子目清单，调用 query_sub_items_api
- 如果用户询问换算系数，调用 get_conversion_factor_api
- 如果用户提供清单内容需要解读，调用 interpret_list_api
- 如果用户询问政策法规，调用 policy_qa_api
- 对于通用问题，使用 smart_answer_api

请根据用户问题智能选择合适的工具，并用自然语言整合结果。
```

### 步骤4：配置变量
添加以下变量：
- region: 地区名称 (默认空)
- project_type: 工程类型 (默认空)
- main_item: 主项名称 (默认空)
- factor_type: 系数类型 (默认空)
- content: 清单内容 (默认空)
- question: 问题内容 (默认空)

### 步骤5：测试应用
1. 保存配置
2. 在对话框中测试以下问题：
   - "北京的建筑工程定额是多少？"
   - "建筑工程的计价规范是什么？"
   - "混凝土工程有哪些子目？"
   - "帮我解读：工程量: 100.5 单位: m³ 单价: 450.00"

### 步骤6：发布应用
1. 测试通过后，点击"发布"
2. 设置应用图标和描述
3. 配置访问权限
4. 生成分享链接

## 故障排除

### 工具调用失败
- 检查Python脚本语法是否正确
- 确认所有依赖包已安装
- 查看Dify平台的错误日志

### 回答不准确
- 检查提示词是否正确配置
- 验证工具参数传递是否正常
- 调整提示词的工具调用规则

### 性能问题
- 优化Python脚本的执行效率
- 考虑使用缓存机制
- 检查网络连接稳定性

## 更新维护
- 定期更新定额数据
- 关注政策法规变化
- 根据用户反馈优化功能
- 监控应用使用情况

---
生成时间: 2026-05-01 13:55:16
