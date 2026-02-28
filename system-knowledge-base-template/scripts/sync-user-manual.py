#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
同步用户操作手册脚本

功能：
1. 自动从功能文档生成用户操作手册
2. 检测功能文档变更
3. 增量更新操作手册

使用：
    python sync-user-manual.py --all              # 同步所有模块
    python sync-user-manual.py --module booking   # 同步指定模块
    python sync-user-manual.py --check            # 检查需要同步的模块
"""

import os
import re
import argparse
from datetime import datetime
from pathlib import Path


class UserManualSyncer:
    """用户操作手册同步器"""

    def __init__(self, kb_path):
        self.kb_path = Path(kb_path)
        self.functions_path = self.kb_path / "references" / "functions" / "modules"
        self.user_manuals_path = self.kb_path / "user-manuals"

    def check_sync_needed(self):
        """检查需要同步的模块"""
        print("🔍 检查需要同步的模块...\n")

        modules_to_sync = []

        # 遍历功能模块
        for module_dir in ["frontend", "backend"]:
            module_path = self.functions_path / module_dir
            if not module_path.exists():
                continue

            for func_file in module_path.glob("*.md"):
                if func_file.name == "index.md":
                    continue

                # 检查对应的操作手册是否存在
                manual_name = func_file.stem + "-guide.md"
                manual_path = self.user_manuals_path / manual_name

                if not manual_path.exists():
                    modules_to_sync.append({
                        "module": func_file.stem,
                        "reason": "操作手册不存在",
                        "func_file": func_file,
                        "manual_file": manual_path
                    })
                else:
                    # 检查文件修改时间
                    func_mtime = func_file.stat().st_mtime
                    manual_mtime = manual_path.stat().st_mtime

                    if func_mtime > manual_mtime:
                        modules_to_sync.append({
                            "module": func_file.stem,
                            "reason": "功能文档已更新",
                            "func_file": func_file,
                            "manual_file": manual_path
                        })

        if modules_to_sync:
            print("需要同步的模块：\n")
            for item in modules_to_sync:
                print(f"  📄 {item['module']}")
                print(f"     原因: {item['reason']}")
                print(f"     功能文档: {item['func_file']}")
                print(f"     操作手册: {item['manual_file']}\n")
        else:
            print("✅ 所有模块已同步，无需更新")

        return modules_to_sync

    def sync_module(self, module_name):
        """同步指定模块的操作手册"""
        print(f"\n📝 同步模块: {module_name}\n")

        # 查找功能文档
        func_file = None
        for module_dir in ["frontend", "backend", "shared"]:
            potential_path = self.functions_path / module_dir / f"{module_name}.md"
            if potential_path.exists():
                func_file = potential_path
                break

        if not func_file:
            print(f"❌ 未找到功能文档: {module_name}.md")
            return False

        # 生成操作手册
        manual_name = f"{module_name}-guide.md"
        manual_path = self.user_manuals_path / manual_name

        print(f"功能文档: {func_file}")
        print(f"操作手册: {manual_path}")

        # 这里应该调用 user-manual-generator skill
        # 由于这是示例脚本，我们只是创建一个占位符
        print("\n⚠️ 请调用 user-manual-generator skill 生成操作手册")
        print(f"   使用命令: 使用 user-manual-generator skill 为 {module_name} 生成操作手册")

        return True

    def sync_all(self):
        """同步所有模块"""
        print("🔄 同步所有模块的操作手册...\n")

        modules_to_sync = self.check_sync_needed()

        if not modules_to_sync:
            print("\n✅ 所有模块已同步")
            return

        print(f"\n需要同步 {len(modules_to_sync)} 个模块")
        print("\n建议逐个模块调用 user-manual-generator skill：\n")

        for item in modules_to_sync:
            print(f"  - 使用 user-manual-generator skill 为 {item['module']} 生成操作手册")


def main():
    parser = argparse.ArgumentParser(description="同步用户操作手册")
    parser.add_argument("--all", action="store_true", help="同步所有模块")
    parser.add_argument("--module", type=str, help="同步指定模块")
    parser.add_argument("--check", action="store_true", help="检查需要同步的模块")
    parser.add_argument("--path", type=str, default=".", help="知识库路径")

    args = parser.parse_args()

    syncer = UserManualSyncer(args.path)

    if args.check:
        syncer.check_sync_needed()
    elif args.all:
        syncer.sync_all()
    elif args.module:
        syncer.sync_module(args.module)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
