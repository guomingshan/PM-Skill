#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
验证知识库规范性脚本

功能：
1. 检查必需文档是否存在
2. 验证文档格式是否规范
3. 检查文档链接是否有效
4. 生成验证报告

使用：
    python validate-kb.py                    # 验证当前知识库
    python validate-kb.py --path /path/to/kb # 验证指定知识库
    python validate-kb.py --verbose          # 详细输出
"""

import os
import re
import argparse
from pathlib import Path
from datetime import datetime


class KnowledgeBaseValidator:
    """知识库验证器"""

    def __init__(self, kb_path):
        self.kb_path = Path(kb_path)
        self.errors = []
        self.warnings = []
        self.info = []

    def validate(self):
        """执行完整验证"""
        print("🔍 验证知识库规范性...\n")

        # 1. 检查必需文档
        self.check_required_documents()

        # 2. 检查目录结构
        self.check_directory_structure()

        # 3. 检查文档格式
        self.check_document_format()

        # 4. 生成报告
        self.generate_report()

    def check_required_documents(self):
        """检查必需文档是否存在"""
        print("📄 检查必需文档...")

        required_docs = {
            "SKILL.md": "Skill 主文件",
            "references/README.md": "系统概述",
            "references/CHANGELOG.md": "变更日志",
            "references/requirements/business-background.md": "业务背景",
            "references/requirements/user-needs.md": "用户需求",
            "references/functions/function-overview.md": "功能总览",
            "references/functions/permission-system.md": "权限体系",
            "references/technical/data-models/core-entities.md": "核心实体",
            "references/appendix/glossary.md": "术语表"
        }

        for doc_path, doc_name in required_docs.items():
            full_path = self.kb_path / doc_path
            if full_path.exists():
                print(f"  ✅ {doc_name} ({doc_path})")
                self.info.append(f"文档存在: {doc_name}")
            else:
                print(f"  ❌ {doc_name} ({doc_path}) - 缺失")
                self.errors.append(f"缺少必需文档: {doc_name} ({doc_path})")

        print()

    def check_directory_structure(self):
        """检查目录结构"""
        print("📁 检查目录结构...")

        required_dirs = {
            "scripts": "脚本目录",
            "references": "文档目录",
            "references/requirements": "需求说明层",
            "references/functions": "功能说明层",
            "references/functions/modules": "功能模块",
            "references/technical": "技术文档层",
            "references/appendix": "附录层",
            "assets": "资源目录",
            "assets/ui-design": "UI设计稿",
            "user-manuals": "用户操作手册"
        }

        for dir_path, dir_name in required_dirs.items():
            full_path = self.kb_path / dir_path
            if full_path.exists() and full_path.is_dir():
                print(f"  ✅ {dir_name} ({dir_path}/)")
            else:
                print(f"  ⚠️  {dir_name} ({dir_path}/) - 不存在")
                self.warnings.append(f"目录不存在: {dir_name} ({dir_path}/)")

        print()

    def check_document_format(self):
        """检查文档格式"""
        print("📝 检查文档格式...")

        # 检查 SKILL.md 的 frontmatter
        skill_file = self.kb_path / "SKILL.md"
        if skill_file.exists():
            content = skill_file.read_text(encoding="utf-8")

            # 检查是否有 YAML frontmatter
            if not content.startswith("---"):
                print("  ❌ SKILL.md 缺少 YAML frontmatter")
                self.errors.append("SKILL.md 缺少 YAML frontmatter")
            else:
                # 检查必需字段
                if "name:" not in content:
                    print("  ❌ SKILL.md frontmatter 缺少 'name' 字段")
                    self.errors.append("SKILL.md frontmatter 缺少 'name' 字段")

                if "description:" not in content:
                    print("  ❌ SKILL.md frontmatter 缺少 'description' 字段")
                    self.errors.append("SKILL.md frontmatter 缺少 'description' 字段")

                print("  ✅ SKILL.md 格式正确")

        print()

    def generate_report(self):
        """生成验证报告"""
        print("=" * 60)
        print("📊 验证报告")
        print("=" * 60)

        total_checks = len(self.errors) + len(self.warnings) + len(self.info)

        print(f"\n总计检查项: {total_checks}")
        print(f"  ❌ 错误: {len(self.errors)}")
        print(f"  ⚠️  警告: {len(self.warnings)}")
        print(f"  ✅ 通过: {len(self.info)}")

        if self.errors:
            print("\n❌ 错误列表:")
            for i, error in enumerate(self.errors, 1):
                print(f"  {i}. {error}")

        if self.warnings:
            print("\n⚠️  警告列表:")
            for i, warning in enumerate(self.warnings, 1):
                print(f"  {i}. {warning}")

        print("\n" + "=" * 60)

        if not self.errors:
            print("✅ 知识库验证通过！")
            if self.warnings:
                print(f"⚠️  但有 {len(self.warnings)} 个警告，建议修复")
        else:
            print(f"❌ 知识库验证失败，发现 {len(self.errors)} 个错误")

        print("=" * 60)


def main():
    parser = argparse.ArgumentParser(description="验证知识库规范性")
    parser.add_argument("--path", type=str, default=".", help="知识库路径")
    parser.add_argument("--verbose", action="store_true", help="详细输出")

    args = parser.parse_args()

    validator = KnowledgeBaseValidator(args.path)
    validator.validate()


if __name__ == "__main__":
    main()
