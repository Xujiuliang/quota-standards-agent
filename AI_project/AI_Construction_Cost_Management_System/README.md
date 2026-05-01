# 造价咨询企业 AI 业务管理系统

## 项目概述
这是一个完整的造价咨询企业业务管理系统，基于AI智能体架构，共19个独立智能体模块，覆盖造价业务、行政人事、财务管理、档案制度、经营决策等全方位功能。

## 目录结构

```
AI_Construction_Cost_Management_System/
├── docs/                          # 项目文档
│   └── architecture.md           # 系统架构文档
├── agents/                        # 智能体模块
│   ├── core_business/            # 造价核心业务智能体 (8个)
│   │   ├── quota_standards_agent/      # 定额规范智能体
│   │   ├── quantity_calculation_agent/ # 工程量计算智能体
│   │   ├── pricing_agent/              # 智能套价计价智能体
│   │   ├── audit_agent/                 # 造价审核校对智能体
│   │   ├── bidding_agent/               # 招投标业务智能体
│   │   ├── contract_agent/              # 合同·变更·签证·结算智能体
│   │   ├── price_market_agent/          # 人材机价格行情智能体
│   │   └── document_processing_agent/    # 造价文档处理智能体
│   ├── management/                # 企业综合管理智能体 (6个)
│   │   ├── archive_management_agent/    # 企业档案管理智能体
│   │   ├── administrative_agent/        # 行政办公管理智能体
│   │   ├── hr_agent/                     # 人事人力资源智能体
│   │   ├── finance_agent/                # 财务管理智能体
│   │   ├── approval_agent/               # 线上审批流程智能体
│   │   └── knowledge_base_agent/         # 企业制度总知识库智能体
│   ├── decision/                  # 老板/管理层决策智能体 (3个)
│   │   ├── project_ledger_agent/         # 全公司项目台账智能体
│   │   ├── dashboard_agent/              # 企业经营管理驾驶舱
│   │   └── data_aggregation_agent/       # 全局数据汇总调度智能体
│   └── support/                   # 系统底层支撑智能体 (2个)
│       ├── script_scheduler_agent/       # Python脚本&GitHub插件调度智能体
│       └── permission_agent/             # 用户角色权限管理智能体
├── scripts/                       # Python脚本库
├── github/                        # GitHub相关配置
└── dify/                          # Dify部署配置
```

## 开发指南
- 每个智能体模块独立开发，可单独部署为Dify应用
- 开发顺序：造价业务 → 企业管理 → 决策支持 → 系统支撑
- 技术栈：Python + VS Code + Git + Dify

## 快速开始
1. 克隆项目到本地
2. 在VS Code中打开项目
3. 根据开发顺序选择智能体模块开始开发
4. 编写Python脚本，实现功能逻辑
5. 提交到GitHub
6. 在Dify中导入部署

## 联系方式
如有问题请联系开发团队。