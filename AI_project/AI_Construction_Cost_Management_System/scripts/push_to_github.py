#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub 推送脚本
自动推送代码到GitHub仓库
"""

import subprocess
import sys
import os
from pathlib import Path


def run_command(command, cwd=None):
    """运行命令并返回结果"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)


def check_git_status():
    """检查Git状态"""
    print("🔍 检查Git状态...")
    success, stdout, stderr = run_command("git status --porcelain")
    if success:
        if stdout.strip():
            print("⚠️  有未提交的文件")
            return False
        else:
            print("✅ 工作目录干净")
            return True
    else:
        print(f"❌ Git状态检查失败: {stderr}")
        return False


def push_to_github(repo_url=None):
    """推送到GitHub"""
    print("\n🚀 开始推送到GitHub...")

    # 检查是否有远程仓库
    success, stdout, stderr = run_command("git remote -v")
    if not success:
        print("❌ 无法获取远程仓库信息")
        return False

    has_origin = "origin" in stdout

    if not has_origin:
        if not repo_url:
            print("❌ 未找到origin远程仓库，请提供GitHub仓库URL")
            print("请先在GitHub上创建仓库，然后运行：")
            print("git remote add origin https://github.com/YOUR_USERNAME/ai-construction-cost-management-system.git")
            return False

        print(f"📝 添加远程仓库: {repo_url}")
        success, _, stderr = run_command(f"git remote add origin {repo_url}")
        if not success:
            print(f"❌ 添加远程仓库失败: {stderr}")
            return False

    # 推送到GitHub
    print("📤 推送代码到GitHub...")
    success, stdout, stderr = run_command("git push -u origin main")
    if success:
        print("✅ 成功推送到GitHub!")
        print(f"输出: {stdout}")
        return True
    else:
        print(f"❌ 推送失败: {stderr}")
        print("可能的解决方案:")
        print("1. 检查GitHub仓库URL是否正确")
        print("2. 确认有推送权限")
        print("3. 如果是第一次推送，可能需要设置上游分支")
        return False


def create_github_repo_guide():
    """创建GitHub仓库指南"""
    print("\n📖 GitHub仓库创建指南:")
    print("1. 访问 https://github.com/new")
    print("2. 仓库名称: ai-construction-cost-management-system")
    print("3. 描述: 造价咨询企业AI业务管理系统")
    print("4. 设为公开或私有")
    print("5. 不要初始化README、.gitignore、license")
    print("6. 点击创建仓库")
    print("7. 复制仓库URL用于推送")


def main():
    """主函数"""
    print("🤖 GitHub推送助手")
    print("=" * 50)

    # 检查Git状态
    if not check_git_status():
        print("请先提交所有更改后再推送")
        return

    # 检查命令行参数
    if len(sys.argv) > 1:
        repo_url = sys.argv[1]
    else:
        repo_url = None

    # 推送到GitHub
    if push_to_github(repo_url):
        print("\n🎉 推送完成！")
        print("现在可以在GitHub上查看你的代码了")
    else:
        create_github_repo_guide()


if __name__ == "__main__":
    main()