# Dify 部署配置指南

## 应用架构
定额规范智能体在Dify中的部署架构：
- **应用类型**：工具型应用 (Tool-based App)
- **模型选择**：GPT-4 或 Claude-3 (支持复杂推理)
- **工具集成**：Python脚本工具

## 部署步骤

### 1. 创建Dify应用
1. 登录Dify平台
2. 点击"创建应用"
3. 选择"自定义工具应用"
4. 应用名称：`定额规范智能体`
5. 描述：`查各地定额、计价规范、子目查询、换算系数、清单规范解读、政策新规答疑`

### 2. 配置工具
1. 添加"代码执行器"工具
2. 上传 `quota_standards_agent.py` 脚本
3. 配置API接口函数：
   - `query_quota_api`
   - `query_pricing_standards_api`
   - `query_sub_items_api`
   - `get_conversion_factor_api`
   - `interpret_list_api`
   - `policy_qa_api`
   - `smart_answer_api`

### 3. 对话配置
```
系统提示词：
你是专业的造价咨询定额规范智能体，负责回答各类定额、规范、政策相关问题。
你具备以下能力：
1. 查询各地建设工程定额数据
2. 解释各类计价规范标准
3. 提供详细的工程子目信息
4. 计算各种换算系数
5. 解读工程量清单内容
6. 解答政策法规相关问题

请用专业、准确、易懂的方式回答用户问题。
```

### 4. 变量配置
- `region`: 地区选择 (北京、上海、广州等)
- `project_type`: 工程类型 (建筑工程、安装工程等)
- `main_item`: 主项名称 (混凝土工程、砌筑工程等)
- `factor_type`: 系数类型 (地区系数、季节系数等)

### 5. 提示词模板
```
用户问题：{user_query}

请根据以下信息回答：
1. 如果是定额查询，调用 query_quota_api({region}, {project_type})
2. 如果是规范查询，调用 query_pricing_standards_api({standard_type})
3. 如果是子目查询，调用 query_sub_items_api({main_item})
4. 如果是系数计算，调用 get_conversion_factor_api({factor_type}, {factor_name})
5. 如果是清单解读，提供清单内容调用 interpret_list_api({content})
6. 如果是政策问题，调用 policy_qa_api({question})
7. 通用问题使用 smart_answer_api({question})

请用自然语言整合工具返回的结果，给出完整的回答。
```

## API 接口文档

### query_quota_api(region: str, project_type: str)
查询指定地区和工程类型的定额数据
- **参数**：
  - `region`: 地区名称 (如: "北京", "上海")
  - `project_type`: 工程类型 (如: "建筑工程", "安装工程")
- **返回**：JSON格式的定额信息

### query_pricing_standards_api(standard_type: str)
查询计价规范标准
- **参数**：
  - `standard_type`: 规范类型 (如: "建筑工程", "安装工程")
- **返回**：JSON格式的规范信息

### query_sub_items_api(main_item: str)
查询工程子目清单
- **参数**：
  - `main_item`: 主项名称 (如: "混凝土工程", "砌筑工程")
- **返回**：JSON数组格式的子目列表

### get_conversion_factor_api(factor_type: str, factor_name: str)
获取换算系数
- **参数**：
  - `factor_type`: 系数类型 (如: "地区系数", "季节系数")
  - `factor_name`: 具体名称 (如: "北京", "夏季")
- **返回**：数值类型的系数

### interpret_list_api(content: str)
解读工程量清单
- **参数**：
  - `content`: 清单文本内容
- **返回**：JSON格式的解析结果

### policy_qa_api(question: str)
政策法规问答
- **参数**：
  - `question`: 问题关键词
- **返回**：相关政策信息列表

### smart_answer_api(question: str)
智能问答接口
- **参数**：
  - `question`: 自然语言问题
- **返回**：智能回答

## 测试用例

### 1. 定额查询测试
```
用户输入：北京的建筑工程定额是多少？
期望输出：显示北京建筑工程的详细定额数据
```

### 2. 规范查询测试
```
用户输入：建筑工程的计价规范是什么？
期望输出：GB 50500-2013 建设工程工程量清单计价规范
```

### 3. 子目查询测试
```
用户输入：混凝土工程有哪些子目？
期望输出：混凝土基础、混凝土柱、混凝土梁等子目列表
```

### 4. 清单解读测试
```
用户输入：帮我解读这个清单：工程量: 100.5 单位: m³ 单价: 450.00
期望输出：工程量100.5立方米，单价450元...
```

## 部署检查清单
- [ ] Dify应用创建完成
- [ ] Python脚本上传成功
- [ ] 所有API接口配置正确
- [ ] 系统提示词设置完成
- [ ] 变量配置正确
- [ ] 提示词模板配置完成
- [ ] 测试用例全部通过
- [ ] 应用发布上线

## 维护建议
- 定期更新定额数据
- 关注政策法规变化
- 收集用户反馈优化回答
- 监控API调用性能