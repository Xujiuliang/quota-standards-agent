#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定额规范智能体 - Quota Standards Agent
功能：查各地定额、计价规范、子目查询、换算系数、清单规范解读、政策新规答疑
"""

import json
import requests
from typing import Dict, List, Optional, Any
import re
from datetime import datetime


class QuotaStandardsAgent:
    """定额规范智能体主类"""

    def __init__(self):
        # 初始化数据存储
        self.quota_data = {}  # 各地定额数据
        self.pricing_standards = {}  # 计价规范
        self.sub_items = {}  # 子目数据
        self.conversion_factors = {}  # 换算系数
        self.policy_updates = []  # 政策新规

        # 加载基础数据
        self._load_base_data()

    def _load_base_data(self):
        """加载基础数据"""
        # 这里可以从文件或数据库加载数据
        # 暂时使用示例数据
        self.quota_data = {
            "北京": {
                "建筑工程": {"人工费": 150, "材料费": 200, "机械费": 100},
                "安装工程": {"人工费": 120, "材料费": 180, "机械费": 80}
            },
            "上海": {
                "建筑工程": {"人工费": 160, "材料费": 210, "机械费": 110},
                "安装工程": {"人工费": 130, "材料费": 190, "机械费": 90}
            }
        }

        self.conversion_factors = {
            "地区系数": {"北京": 1.0, "上海": 1.05, "广州": 0.95},
            "季节系数": {"夏季": 1.1, "冬季": 0.9, "春秋": 1.0},
            "难度系数": {"简单": 0.8, "一般": 1.0, "复杂": 1.3}
        }

    def query_quota(self, region: str, project_type: str) -> Dict[str, Any]:
        """查询各地定额"""
        if region in self.quota_data and project_type in self.quota_data[region]:
            return {
                "region": region,
                "project_type": project_type,
                "quota": self.quota_data[region][project_type],
                "timestamp": datetime.now().isoformat()
            }
        return {"error": f"未找到{region}地区{project_type}的定额数据"}

    def query_pricing_standards(self, standard_type: str) -> Dict[str, Any]:
        """查询计价规范"""
        standards = {
            "建筑工程": "GB 50500-2013 建设工程工程量清单计价规范",
            "安装工程": "GB 50856-2013 建设工程工程量清单计价规范",
            "市政工程": "GB 50857-2013 建设工程工程量清单计价规范"
        }

        if standard_type in standards:
            return {
                "standard_type": standard_type,
                "standard": standards[standard_type],
                "description": f"{standard_type}的计价规范标准"
            }
        return {"error": f"未找到{standard_type}的计价规范"}

    def query_sub_items(self, main_item: str) -> List[Dict[str, Any]]:
        """子目查询"""
        sub_items_data = {
            "混凝土工程": [
                {"code": "010101001", "name": "混凝土基础", "unit": "m³", "price": 450},
                {"code": "010101002", "name": "混凝土柱", "unit": "m³", "price": 480},
                {"code": "010101003", "name": "混凝土梁", "unit": "m³", "price": 460}
            ],
            "砌筑工程": [
                {"code": "010201001", "name": "砖基础", "unit": "m³", "price": 320},
                {"code": "010201002", "name": "砖墙", "unit": "m³", "price": 350}
            ]
        }

        return sub_items_data.get(main_item, [])

    def get_conversion_factor(self, factor_type: str, factor_name: str) -> float:
        """获取换算系数"""
        if factor_type in self.conversion_factors and factor_name in self.conversion_factors[factor_type]:
            return self.conversion_factors[factor_type][factor_name]
        return 1.0

    def interpret_list_standard(self, content: str) -> Dict[str, Any]:
        """清单规范解读"""
        # 使用正则表达式解析清单内容
        patterns = {
            "工程量": r"工程量[:：]\s*([\d.]+)",
            "单位": r"单位[:：]\s*(\w+)",
            "单价": r"单价[:：]\s*([\d.]+)",
            "合价": r"合价[:：]\s*([\d.]+)"
        }

        result = {}
        for key, pattern in patterns.items():
            match = re.search(pattern, content, re.IGNORECASE)
            if match:
                result[key] = match.group(1)

        return {
            "original_content": content,
            "parsed_data": result,
            "interpretation": self._generate_interpretation(result)
        }

    def _generate_interpretation(self, data: Dict[str, Any]) -> str:
        """生成解读说明"""
        if not data:
            return "无法解析清单内容，请检查格式"

        interpretation = "清单解读："
        if "工程量" in data:
            interpretation += f"工程量为{data['工程量']}"
        if "单位" in data:
            interpretation += f"{data['单位']}，"
        if "单价" in data:
            interpretation += f"单价{data['单价']}元，"
        if "合价" in data:
            interpretation += f"合价{data['合价']}元"

        return interpretation

    def query_policy_updates(self, keyword: str = "") -> List[Dict[str, Any]]:
        """政策新规答疑"""
        # 示例政策数据
        policies = [
            {
                "title": "关于调整建设工程造价管理规定的通知",
                "date": "2024-03-01",
                "content": "调整各地建设工程造价管理相关规定，提高工程造价透明度",
                "category": "造价管理"
            },
            {
                "title": "工程量清单计价规范更新",
                "date": "2024-01-15",
                "content": "更新工程量清单计价规范，增加绿色建造相关条款",
                "category": "计价规范"
            }
        ]

        if keyword:
            filtered = [p for p in policies if keyword.lower() in p["title"].lower() or keyword.lower() in p["content"].lower()]
            return filtered

        return policies

    def answer_question(self, question: str) -> str:
        """智能问答接口"""
        question = question.lower()

        # 关键词匹配
        if "定额" in question and "北京" in question:
            return self._format_response(self.query_quota("北京", "建筑工程"))

        elif "计价规范" in question:
            return self._format_response(self.query_pricing_standards("建筑工程"))

        elif "子目" in question:
            sub_items = self.query_sub_items("混凝土工程")
            return f"混凝土工程子目：{json.dumps(sub_items, ensure_ascii=False, indent=2)}"

        elif "换算系数" in question:
            factor = self.get_conversion_factor("地区系数", "上海")
            return f"上海地区系数：{factor}"

        elif "政策" in question or "新规" in question:
            policies = self.query_policy_updates()
            return f"最新政策：{json.dumps(policies, ensure_ascii=False, indent=2)}"

        else:
            return "抱歉，我无法理解您的问题。请尝试询问定额、规范、子目、系数或政策相关问题。"

    def _format_response(self, data: Any) -> str:
        """格式化响应"""
        if isinstance(data, dict):
            return json.dumps(data, ensure_ascii=False, indent=2)
        elif isinstance(data, list):
            return json.dumps(data, ensure_ascii=False, indent=2)
        else:
            return str(data)


# API接口函数（供Dify调用）
def query_quota_api(region: str, project_type: str) -> str:
    """查询定额API"""
    agent = QuotaStandardsAgent()
    result = agent.query_quota(region, project_type)
    return agent._format_response(result)


def query_pricing_standards_api(standard_type: str) -> str:
    """查询计价规范API"""
    agent = QuotaStandardsAgent()
    result = agent.query_pricing_standards(standard_type)
    return agent._format_response(result)


def query_sub_items_api(main_item: str) -> str:
    """子目查询API"""
    agent = QuotaStandardsAgent()
    result = agent.query_sub_items(main_item)
    return agent._format_response(result)


def get_conversion_factor_api(factor_type: str, factor_name: str) -> str:
    """获取换算系数API"""
    agent = QuotaStandardsAgent()
    result = agent.get_conversion_factor(factor_type, factor_name)
    return f"换算系数：{result}"


def interpret_list_api(content: str) -> str:
    """清单解读API"""
    agent = QuotaStandardsAgent()
    result = agent.interpret_list_standard(content)
    return agent._format_response(result)


def policy_qa_api(question: str) -> str:
    """政策问答API"""
    agent = QuotaStandardsAgent()
    policies = agent.query_policy_updates(question)
    if policies:
        return agent._format_response(policies)
    else:
        return "未找到相关政策信息"


def smart_answer_api(question: str) -> str:
    """智能问答API"""
    agent = QuotaStandardsAgent()
    return agent.answer_question(question)


if __name__ == "__main__":
    # 测试代码
    agent = QuotaStandardsAgent()

    print("=== 定额规范智能体测试 ===")

    # 测试查询定额
    print("\n1. 查询北京建筑工程定额:")
    print(query_quota_api("北京", "建筑工程"))

    # 测试计价规范
    print("\n2. 查询建筑工程计价规范:")
    print(query_pricing_standards_api("建筑工程"))

    # 测试子目查询
    print("\n3. 查询混凝土工程子目:")
    print(query_sub_items_api("混凝土工程"))

    # 测试换算系数
    print("\n4. 查询上海地区系数:")
    print(get_conversion_factor_api("地区系数", "上海"))

    # 测试清单解读
    print("\n5. 清单解读:")
    test_content = "工程量: 100.5 单位: m³ 单价: 450.00 合价: 45225.00"
    print(interpret_list_api(test_content))

    # 测试政策查询
    print("\n6. 政策新规查询:")
    print(policy_qa_api("造价管理"))

    # 测试智能问答
    print("\n7. 智能问答:")
    print(smart_answer_api("北京的建筑工程定额是多少？"))