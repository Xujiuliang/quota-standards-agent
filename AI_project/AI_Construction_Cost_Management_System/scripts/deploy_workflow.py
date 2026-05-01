#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
部署工作流执行脚本
自动化执行GitHub推送和Dify部署准备
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, description=""):
    """运行命令"""
    print(f"\n🔧 {description}")
    print(f"执行: {command}")

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )

        if result.returncode == 0:
            print("✅ 成功")
            if result.stdout.strip():
                print(f"输出: {result.stdout}")
            return True
        else:
            print(f"❌ 失败: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ 错误: {str(e)}")
        return False


def check_prerequisites():
    """检查前提条件"""
    print("🔍 检查前提条件...")

    # 检查Git
    if not run_command("git --version", "检查Git安装"):
        print("请先安装Git")
        return False

    # 检查Python
    if not run_command("python --version", "检查Python安装"):
        print("请先安装Python")
        return False

    # 检查项目结构
    project_root = Path(__file__).parent.parent
    required_files = [
        "README.md",
        "agents/core_business/quota_standards_agent/quota_standards_agent.py",
        "dify/deployment_guide.md"
    ]

    for file_path in required_files:
        if not (project_root / file_path).exists():
            print(f"❌ 缺少文件: {file_path}")
            return False

    print("✅ 前提条件检查通过")
    return True


def push_to_github():
    """推送到GitHub"""
    print("\n" + "="*60)
    print("🚀 步骤2: 推送到GitHub")
    print("="*60)

    # 运行GitHub推送脚本
    script_path = Path(__file__).parent / "push_to_github.py"
    if len(sys.argv) > 1:
        repo_url = sys.argv[1]
        success = run_command(f"python {script_path} {repo_url}", "执行GitHub推送")
    else:
        success = run_command(f"python {script_path}", "执行GitHub推送")

    if success:
        print("🎉 GitHub推送完成！")
        return True
    else:
        print("⚠️ GitHub推送失败，请手动执行")
        return False


def prepare_dify_deployment():
    """准备Dify部署"""
    print("\n" + "="*60)
    print("📦 步骤3: 准备Dify部署")
    print("="*60)

    # 运行Dify部署准备脚本
    script_path = Path(__file__).parent / "prepare_dify_deployment.py"
    success = run_command(f"python {script_path}", "执行Dify部署准备")

    if success:
        print("🎉 Dify部署准备完成！")
        return True
    else:
        print("❌ Dify部署准备失败")
        return False


def show_deployment_summary():
    """显示部署总结"""
    print("\n" + "="*60)
    print("📋 部署总结")
    print("="*60)

    project_root = Path(__file__).parent.parent

    print("✅ 已完成:")
    print("1. 智能体代码开发 ✓")
    print("2. Git版本控制 ✓")
    print("3. GitHub推送准备 ✓")
    print("4. Dify部署准备 ✓")

    print("\n📁 生成的文件:")
    deployment_files = [
        "dify/quota_standards_agent_deployment/",
        "dify/quota_standards_agent_tool_config.json",
        "dify/quota_standards_agent_prompt_template.json",
        "dify/quota_standards_agent_dify_guide.md",
        "scripts/push_to_github.py",
        "scripts/prepare_dify_deployment.py"
    ]

    for file_path in deployment_files:
        full_path = project_root / file_path
        if full_path.exists():
            print(f"  ✓ {file_path}")

    print("\n🚀 下一步操作:")
    print("1. 在GitHub上创建仓库 (如果还没有)")
    print("2. 运行: python scripts/push_to_github.py <你的仓库URL>")
    print("3. 访问Dify平台，按照 dify/quota_standards_agent_dify_guide.md 部署")
    print("4. 测试应用功能")

    print("\n🔗 重要链接:")
    print("- 项目地址: https://github.com/YOUR_USERNAME/ai-construction-cost-management-system")
    print("- Dify平台: https://dify.ai")
    print("- 部署指南: dify/quota_standards_agent_dify_guide.md")


def main():
    """主函数"""
    print("🤖 造价咨询企业AI业务管理系统 - 部署工作流")
    print("="*60)

    # 检查前提条件
    if not check_prerequisites():
        sys.exit(1)

    # 步骤1: 代码已开发完成
    print("\n" + "="*60)
    print("✅ 步骤1: 代码开发 - 已完成")
    print("="*60)
    print("定额规范智能体开发完成，包含以下功能:")
    print("- 各地定额查询")
    print("- 计价规范查询")
    print("- 子目查询")
    print("- 换算系数计算")
    print("- 清单规范解读")
    print("- 政策新规答疑")

    # 推送到GitHub
    github_success = push_to_github()

    # 准备Dify部署
    dify_success = prepare_dify_deployment()

    # 显示总结
    show_deployment_summary()

    print("\n" + "="*60)
    if github_success and dify_success:
        print("🎉 全部部署准备工作完成！可以开始使用系统了")
    else:
        print("⚠️ 部分步骤需要手动完成，请查看上述指导")
    print("="*60)


if __name__ == "__main__":
    main()