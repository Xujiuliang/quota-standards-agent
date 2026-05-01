#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dify 部署准备脚本
准备定额规范智能体的Dify部署文件
"""

import json
import os
from pathlib import Path
from datetime import datetime


class DifyDeploymentPreparer:
    """Dify部署准备器"""

    def __init__(self, agent_name="quota_standards_agent"):
        self.agent_name = agent_name
        self.project_root = Path(__file__).parent.parent
        self.agent_path = self.project_root / "agents" / "core_business" / agent_name
        self.dify_path = self.project_root / "dify"

    def create_tool_config(self):
        """创建工具配置文件"""
        tool_config = {
            "name": "定额规范智能体",
            "description": "查各地定额、计价规范、子目查询、换算系数、清单规范解读、政策新规答疑",
            "version": "1.0.0",
            "author": "AI Construction Cost Management System",
            "created_at": datetime.now().isoformat(),
            "tools": [
                {
                    "name": "query_quota_api",
                    "description": "查询各地定额数据",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "region": {
                                "type": "string",
                                "description": "地区名称，如：北京、上海、广州"
                            },
                            "project_type": {
                                "type": "string",
                                "description": "工程类型，如：建筑工程、安装工程"
                            }
                        },
                        "required": ["region", "project_type"]
                    }
                },
                {
                    "name": "query_pricing_standards_api",
                    "description": "查询计价规范标准",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "standard_type": {
                                "type": "string",
                                "description": "规范类型，如：建筑工程、安装工程"
                            }
                        },
                        "required": ["standard_type"]
                    }
                },
                {
                    "name": "query_sub_items_api",
                    "description": "查询工程子目清单",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "main_item": {
                                "type": "string",
                                "description": "主项名称，如：混凝土工程、砌筑工程"
                            }
                        },
                        "required": ["main_item"]
                    }
                },
                {
                    "name": "get_conversion_factor_api",
                    "description": "获取换算系数",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "factor_type": {
                                "type": "string",
                                "description": "系数类型，如：地区系数、季节系数"
                            },
                            "factor_name": {
                                "type": "string",
                                "description": "具体名称，如：北京、夏季"
                            }
                        },
                        "required": ["factor_type", "factor_name"]
                    }
                },
                {
                    "name": "interpret_list_api",
                    "description": "解读工程量清单",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "content": {
                                "type": "string",
                                "description": "清单文本内容"
                            }
                        },
                        "required": ["content"]
                    }
                },
                {
                    "name": "policy_qa_api",
                    "description": "政策法规问答",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "question": {
                                "type": "string",
                                "description": "问题关键词"
                            }
                        },
                        "required": ["question"]
                    }
                },
                {
                    "name": "smart_answer_api",
                    "description": "智能问答接口",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "question": {
                                "type": "string",
                                "description": "自然语言问题"
                            }
                        },
                        "required": ["question"]
                    }
                }
            ]
        }

        config_path = self.dify_path / f"{self.agent_name}_tool_config.json"
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(tool_config, f, ensure_ascii=False, indent=2)

        print(f"✅ 工具配置文件已创建: {config_path}")
        return config_path

    def create_prompt_template(self):
        """创建提示词模板"""
        prompt_template = {
            "system_prompt": """你是专业的造价咨询定额规范智能体，负责回答各类定额、规范、政策相关问题。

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

请根据用户问题智能选择合适的工具，并用自然语言整合结果。""",

            "user_prompt_template": """用户问题：{user_query}

请分析用户意图，选择合适的工具回答：

地区相关：{region}
工程类型：{project_type}
主项名称：{main_item}
系数类型：{factor_type}
清单内容：{content}
问题关键词：{question}

请调用相应工具并给出完整回答。""",

            "variables": [
                {
                    "name": "region",
                    "type": "string",
                    "description": "地区名称",
                    "default": ""
                },
                {
                    "name": "project_type",
                    "type": "string",
                    "description": "工程类型",
                    "default": ""
                },
                {
                    "name": "main_item",
                    "type": "string",
                    "description": "主项名称",
                    "default": ""
                },
                {
                    "name": "factor_type",
                    "type": "string",
                    "description": "系数类型",
                    "default": ""
                },
                {
                    "name": "content",
                    "type": "string",
                    "description": "清单内容",
                    "default": ""
                },
                {
                    "name": "question",
                    "type": "string",
                    "description": "问题内容",
                    "default": ""
                }
            ]
        }

        prompt_path = self.dify_path / f"{self.agent_name}_prompt_template.json"
        with open(prompt_path, 'w', encoding='utf-8') as f:
            json.dump(prompt_template, f, ensure_ascii=False, indent=2)

        print(f"✅ 提示词模板已创建: {prompt_path}")
        return prompt_path

    def create_deployment_package(self):
        """创建部署包"""
        print("\n📦 创建Dify部署包...")

        # 创建部署目录
        deploy_dir = self.dify_path / f"{self.agent_name}_deployment"
        deploy_dir.mkdir(exist_ok=True)

        # 复制核心文件
        import shutil

        # 复制Python脚本
        script_src = self.agent_path / f"{self.agent_name}.py"
        script_dst = deploy_dir / f"{self.agent_name}.py"
        if script_src.exists():
            shutil.copy2(script_src, script_dst)
            print(f"✅ 复制脚本文件: {script_dst}")

        # 复制requirements
        req_src = self.agent_path / "requirements.txt"
        req_dst = deploy_dir / "requirements.txt"
        if req_src.exists():
            shutil.copy2(req_src, req_dst)
            print(f"✅ 复制依赖文件: {req_dst}")

        # 复制README
        readme_src = self.agent_path / "README.md"
        readme_dst = deploy_dir / "README.md"
        if readme_src.exists():
            shutil.copy2(readme_src, readme_dst)
            print(f"✅ 复制说明文件: {readme_dst}")

        # 创建部署说明
        deployment_readme = f"""# 定额规范智能体 - Dify部署包

## 文件说明
- `{self.agent_name}.py`: 核心智能体脚本
- `requirements.txt`: Python依赖包
- `README.md`: 功能说明文档

## Dify部署步骤
1. 登录Dify平台
2. 创建新的工具型应用
3. 上传 `{self.agent_name}.py` 脚本
4. 配置工具接口
5. 设置提示词模板
6. 测试并发布应用

## 依赖安装
```bash
pip install -r requirements.txt
```

## 测试运行
```bash
python {self.agent_name}.py
```

创建时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

        readme_path = deploy_dir / "DEPLOYMENT_README.md"
        with open(readme_path, 'w', encoding='utf-8') as f:
            f.write(deployment_readme)

        print(f"✅ 部署说明已创建: {readme_path}")
        print(f"📁 部署包位置: {deploy_dir}")

        return deploy_dir

    def generate_deployment_guide(self):
        """生成部署指南"""
        guide_content = f"""# 定额规范智能体 Dify部署指南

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
生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

        guide_path = self.dify_path / f"{self.agent_name}_dify_guide.md"
        with open(guide_path, 'w', encoding='utf-8') as f:
            f.write(guide_content)

        print(f"✅ 部署指南已生成: {guide_path}")
        return guide_path

    def run_preparation(self):
        """运行所有准备步骤"""
        print("🚀 开始准备Dify部署...")
        print("=" * 60)

        # 创建工具配置
        self.create_tool_config()

        # 创建提示词模板
        self.create_prompt_template()

        # 创建部署包
        self.create_deployment_package()

        # 生成部署指南
        self.generate_deployment_guide()

        print("\n" + "=" * 60)
        print("🎉 Dify部署准备完成！")
        print("\n📋 接下来请：")
        print("1. 按照 dify/quota_standards_agent_dify_guide.md 进行部署")
        print("2. 使用 dify/quota_standards_agent_deployment/ 目录中的文件")
        print("3. 参考 dify/quota_standards_agent_tool_config.json 配置工具")
        print("4. 使用 dify/quota_standards_agent_prompt_template.json 配置提示词")


def main():
    """主函数"""
    preparer = DifyDeploymentPreparer()
    preparer.run_preparation()


if __name__ == "__main__":
    main()