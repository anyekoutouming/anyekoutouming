#!/usr/bin/env python3
"""
Dify workflow YAML 变量检查脚本。
提取 conversation_variables 中已声明的变量名、文件中被引用的 {{#conversation.XXX#}}，
并输出未声明却被引用的变量（需在 conversation_variables 中补全）。
用法: python check_variables.py <path-to-workflow.yml>
"""

import re
import sys
from pathlib import Path


def load_yaml_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def extract_declared(text: str) -> set:
    """从 workflow.conversation_variables 块中提取已声明的 name。"""
    declared = set()
    start = text.find("conversation_variables:")
    if start == -1:
        return declared
    block = text[start:]
    # 截断到 environment_variables: 或 features: 等下一顶级 key，避免把其它块的 name 算进来
    end_m = re.search(r"\n  (environment_variables|features|graph)\s*:", block)
    if end_m:
        block = block[: end_m.start()]
    for m in re.finditer(r"\n\s+name:\s*([^\s\n]+)", block):
        declared.add(m.group(1).strip())
    return declared


def extract_referenced(text: str) -> set:
    """提取全文 {{#conversation.XXX#}} 中的 XXX。"""
    return set(re.findall(r"\{\{#conversation\.([^#]+)#\}\}", text))


def main():
    if len(sys.argv) < 2:
        print("用法: python check_variables.py <path-to-workflow.yml>", file=sys.stderr)
        sys.exit(1)
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"文件不存在: {path}", file=sys.stderr)
        sys.exit(1)
    text = load_yaml_text(str(path))
    declared = extract_declared(text)
    referenced = extract_referenced(text)
    missing = referenced - declared
    unused = declared - referenced
    print("## 变量检查结果")
    print(f"已声明: {sorted(declared)}")
    print(f"被引用: {sorted(referenced)}")
    print(f"未声明却被引用（需补全）: {sorted(missing) if missing else '无'}")
    if unused:
        print(f"已声明但未引用（可考虑清理）: {sorted(unused)}")
    if missing:
        sys.exit(2)  # 存在需修复项
    sys.exit(0)


if __name__ == "__main__":
    main()
