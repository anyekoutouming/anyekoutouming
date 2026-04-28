"""
Skills Cross-Workspace Management Script
分级分类 + 全量管理 + symlink 到 ~/.claude/skills/

运行方式：
  python manage_skills.py --dry-run       # 预览，不执行
  python manage_skills.py --apply         # 实际执行
  python manage_skills.py --status        # 显示当前状态
"""

import argparse
import re
import shutil
from pathlib import Path

# ── 路径配置 ──────────────────────────────────────────────────────────────────
HOME = Path.home()
GLOBAL_SKILLS_DIR = Path(r"C:\Users\27375\.agents\skills")       # 全局技能库（本脚本所在目录）
CLAUDE_SKILLS_DIR = HOME / ".claude" / "skills"                  # Claude Code 原生全局路径
WORKSPACE_SKILLS_DIR = Path(r"C:\Users\27375\Documents\BaiduSyncdisk\理论\窗\.agents\skills")  # 论文工作区

# ── 分类定义 ──────────────────────────────────────────────────────────────────
# A类：跨工作区通用，需同步到 GLOBAL_SKILLS_DIR 并 symlink 到 ~/.claude/skills/
# B类：项目专用，仅在论文工作区保留
# C类：已废弃，保留在工作区但不推广

# 从 WORKSPACE_SKILLS_DIR 提升为全局的 A 类 skills（在全局目录中还没有的）
PROMOTE_TO_GLOBAL = [
    "anthropics-task-management",
    "chachamaru127-handoff",
    "claude-code-bailian",
    "copilot-gpt4.1-marathon-mode",
    "copilot-gpt4.1-optimization",
    "davila7-literature-review",
    "davila7-scientific-slides",
    "davila7-session-handoff",
    "fabioc-aloha-academic-research-skill",
    "jobs-presentation-style",
    "network-resource-reuse",
    "parcadei-create-handoff",
    "parcadei-resume-handoff",
    "qwen-performance-boost",
    "similar-project-web-search",
    "stephendolan-daily-claude-code-recap",
    "taylorhuston-improve-processes",
    "xiaobai-beginner-mode",
    "zachbeta-daily-summary-base",
    "academic-pptx-dengxian",
    "copilot-thesis-collab-governor",   # 虽含 thesis 但用于多 agent 协作，通用
    "thesis-skill-routing-map",          # skill 路由地图，全局有用
    "thesis-overnight-marathon",         # 含 thesis 但模式本身通用
    "hermes-openclaw-stability-guard",   # 远程自动化，通用
    "gs-advanced-search",
    "gs-cited-by",
    "gs-export",
    "gs-fulltext",
    "gs-navigate-pages",
    "gs-search",
]

# B类：论文/建筑专用，保留在工作区不提升
PROJECT_SPECIFIC = [
    "arch-thinking-mode",
    "fu-xiao-architectural-thinking-style",
    "architecture-design-site-search",
    "bahayonghang-latex-thesis-zh",
    "theory-research-writing-cycle",
    "thesis-agent-learning",
    "thesis-argument-supplement",
    "thesis-ch6-figure-text-linking",
    "thesis-chapter6-strategy-writing",
    "thesis-citation-crossref-hardening",
    "thesis-citation-governance",
    "thesis-claude-cursor-contract",
    "thesis-closure-gate",
    "thesis-collab-routing-gate",
    "thesis-decision-language-calibration",
    "thesis-docx-auto",
    "thesis-docx-format-pipeline",
    "thesis-format-comprehensive-audit",
    "thesis-human-scholar-voice",
    "thesis-ljg-style-kernel",
    "thesis-long-task-progress-window",
    "thesis-mainline-reverse-check",
    "thesis-paraphrase-source",
    "thesis-pdf-visual-inspection",
    "thesis-pmo-governance",
    "thesis-ppt-style-dengyang",
    "thesis-rag-paraphrase-materialization",
    "thesis-resource-retrieval-playbook",
    "thesis-retrospective",
    "thesis-runbook-executor",
    "thesis-self-review-reinforce",
    "thesis-subagent-self-review",
    "thesis-task-execute",
    "thesis-theory-deepen",
    "thesis-word-docx-infra",
    "thesis-workflow-optimization",
    "thesis-writing-method",
    "thesis-writing-methodology",
    "thesis-writing-methods-consolidated",
    "reference-naming-governance",
    "reference-pdf-txt-conversion",
    "reference-workflow-file-management",
    "kg-geometric-grayscale-viz",
    "kg-html-render-pyvis",
    "kg-resource-reuse-pack",
    "kg-visualization-entity-extraction",
    "wechat-article-scraper",
    "wechat-mp-batched-fullscan",
    "wechat-mp-full-harvest",
    "wechat-mp-scraper",
    "wechat-writing-methodology",
    "copilot-claudecode-collab",          # 本工作区版本，全局目录已有
]

# C类：已废弃
DEPRECATED = [
    "kg-geometric-grayscale-viz",
    "kg-html-render-pyvis",
]

# 全局仓库分类台账：用于 README 对齐、状态审计与后续治理。
GLOBAL_CATEGORIES = {
    "AI执行模式": [
        "copilot-yolo-mode",
        "copilot-near-marathon-mode",
        "copilot-auto-routing-mode",
        "overnight-marathon",
        "task-model-routing",
        "copilot-gpt4.1-marathon-mode",
        "copilot-gpt4.1-optimization",
        "qwen-performance-boost",
    ],
    "文档与内容生成": [
        "pptx",
        "academic-pptx-dengxian",
        "jobs-presentation-style",
        "daily-report",
        "zachbeta-daily-summary-base",
        "stephendolan-daily-claude-code-recap",
    ],
    "学术研究与写作": [
        "davila7-literature-review",
        "davila7-scientific-slides",
        "davila7-session-handoff",
        "fabioc-aloha-academic-research-skill",
        "research-supplement",
        "book-core-concept-extraction",
        "scientific-slides",
    ],
    "工作流与项目管理": [
        "workspace-retro",
        "workspace-bootstrap",
        "project-file-management",
        "anthropics-task-management",
        "knowledge-base-builder",
        "taylorhuston-improve-processes",
        "chachamaru127-handoff",
        "parcadei-create-handoff",
        "parcadei-resume-handoff",
        "thesis-pmo-governance",
        "thesis-file-management-workflow",
        "thesis-agent-learning",
    ],
    "工具与平台集成": [
        "smithery-ai-cli",
        "claude-code-bailian",
        "python-env-unblocker",
        "update-cursor-settings",
        "create-skill",
        "create-rule",
        "create-subagent",
        "migrate-to-skills",
        "dify-dsl-generator",
        "dify-workflow-builder",
        "dify-workflow-skills",
        "dify-workflow-variable-check",
    ],
    "搜索与资源发现": [
        "network-resource-reuse",
        "similar-project-web-search",
        "architecture-design-site-search",
    ],
    "教育内容与选题生成": [
        "k12-pm-agent",
        "xiaobai-beginner-mode",
    ],
    "论文专项与格式链": [
        "copilot-thesis-collab-governor",
        "thesis-skill-routing-map",
        "thesis-overnight-marathon",
        "hermes-openclaw-stability-guard",
        "reference-pdf-txt-conversion",
        "thesis-deai-writing",
        "thesis-docx-format-pipeline",
        "thesis-format-comprehensive-audit",
        "thesis-paraphrase-source",
        "copilot-claudecode-collab",
    ],
    "补充研究与内容资产": [
        "book-core-concept-extraction",
        "research-supplement",
        "scientific-slides",
        "doc-recap-writing",
    ],
}


def get_categorized_global_skills():
    """返回分类台账中声明过的全局 skills 集合"""
    categorized = set()
    for names in GLOBAL_CATEGORIES.values():
        categorized.update(names)
    return categorized


def audit_global_categories(global_skills: set[str]):
    """审计全局 skills 的分类覆盖情况"""
    categorized = get_categorized_global_skills()
    uncategorized = sorted(global_skills - categorized)
    configured_but_missing = sorted(categorized - global_skills)

    print(f"\n[全局分类覆盖] 已分类 {len(global_skills) - len(uncategorized)} / {len(global_skills)}")
    for category, names in GLOBAL_CATEGORIES.items():
        present = [name for name in names if name in global_skills]
        print(f"  - {category}: {len(present)} 个")

    if uncategorized:
        print(f"\n[未分类的全局 skills] ({len(uncategorized)} 个):")
        for name in uncategorized:
            print(f"  - {name}")

    if configured_but_missing:
        print(f"\n[分类台账已声明但全局目录不存在] ({len(configured_but_missing)} 个):")
        for name in configured_but_missing:
            print(f"  - {name}")


def audit_readme_coverage(global_skills: set[str]):
    """审计 README 是否覆盖全部全局 skills 链接"""
    readme_path = GLOBAL_SKILLS_DIR / "README.md"
    if not readme_path.exists():
        print("\n[README 覆盖审计] README.md 不存在")
        return

    content = readme_path.read_text(encoding="utf-8", errors="ignore")
    linked = set(re.findall(r"\[([^\]]+)\]\([^\)]+\)", content))
    missing = sorted(global_skills - linked)

    print(f"\n[README 覆盖审计] 已覆盖 {len(global_skills) - len(missing)} / {len(global_skills)}")
    if missing:
        print(f"[README 未覆盖 skills] ({len(missing)} 个):")
        for name in missing:
            print(f"  - {name}")


def get_global_skills():
    """列出全局目录中已有的 skills"""
    return {d.name for d in GLOBAL_SKILLS_DIR.iterdir()
            if d.is_dir() and not d.name.startswith(('_', '.'))}


def get_claude_skills():
    """列出已 symlink 到 ~/.claude/skills/ 的 skills"""
    if not CLAUDE_SKILLS_DIR.exists():
        return set()
    return {d.name for d in CLAUDE_SKILLS_DIR.iterdir()
            if d.is_dir() and not d.name.startswith('_')}


def get_workspace_skills():
    """列出工作区 skills"""
    if not WORKSPACE_SKILLS_DIR.exists():
        return set()
    return {d.name for d in WORKSPACE_SKILLS_DIR.iterdir()
            if d.is_dir() and not d.name.startswith(('_', 'registry'))}


def promote_skill(skill_name: str, dry_run: bool = True):
    """将工作区 skill 复制到全局目录"""
    src = WORKSPACE_SKILLS_DIR / skill_name
    dst = GLOBAL_SKILLS_DIR / skill_name

    if not src.exists():
        print(f"  [SKIP] {skill_name} - 工作区不存在")
        return False
    if dst.exists():
        print(f"  [EXIST] {skill_name} - 全局目录已有")
        return False

    print(f"  [COPY] {skill_name}  {src} → {dst}")
    if not dry_run:
        shutil.copytree(str(src), str(dst), ignore=shutil.ignore_patterns('.git', '.gitmodules'))
    return True


def create_symlink(skill_name: str, dry_run: bool = True):
    """在 ~/.claude/skills/ 创建指向全局目录的 Junction（目录联接）"""
    target = GLOBAL_SKILLS_DIR / skill_name
    link = CLAUDE_SKILLS_DIR / skill_name

    if not target.exists():
        print(f"  [SKIP] {skill_name} - 全局目录无此 skill")
        return False
    if link.exists() or link.is_symlink():
        print(f"  [EXIST] {skill_name} - symlink 已存在")
        return False

    print(f"  [JUNC] {skill_name}  ~/.claude/skills/{skill_name} → {target}")
    if not dry_run:
        CLAUDE_SKILLS_DIR.mkdir(parents=True, exist_ok=True)
        import subprocess
        result = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link), str(target)],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            print(f"    [ERROR] {result.stderr.strip()}")
            return False
    return True


def status():
    """显示三层结构状态"""
    global_skills = get_global_skills()
    claude_skills = get_claude_skills()
    workspace_skills = get_workspace_skills()

    print(f"\n{'='*60}")
    print(f"全局技能库  (C:\\Users\\27375\\.agents\\skills\\): {len(global_skills)} 个")
    print(f"Claude全局  (~/.claude/skills/):              {len(claude_skills)} 个")
    print(f"论文工作区  (.agents/skills/):                {len(workspace_skills)} 个")
    print(f"{'='*60}")

    # 全局有但 Claude 未 symlink 的
    not_linked = global_skills - claude_skills
    if not_linked:
        print(f"\n[待 symlink 到 ~/.claude/skills/] ({len(not_linked)} 个):")
        for s in sorted(not_linked):
            print(f"  - {s}")

    # 工作区 A 类未提升的
    to_promote = set(PROMOTE_TO_GLOBAL) & workspace_skills - global_skills
    if to_promote:
        print(f"\n[待提升到全局目录] ({len(to_promote)} 个):")
        for s in sorted(to_promote):
            print(f"  - {s}")

    # 全局中 B/C 类（不应在全局目录）
    b_in_global = global_skills & (set(PROJECT_SPECIFIC) | set(DEPRECATED))
    if b_in_global:
        print(f"\n[全局目录中的项目专用/废弃 skills] ({len(b_in_global)} 个):")
        for s in sorted(b_in_global):
            print(f"  - {s}")

    audit_global_categories(global_skills)
    audit_readme_coverage(global_skills)


def apply(dry_run: bool = True):
    """执行全量分类管理"""
    mode = "DRY-RUN" if dry_run else "APPLY"
    print(f"\n{'='*60}")
    print(f"Skills 全量管理  [{mode}]")
    print(f"{'='*60}")

    global_skills = get_global_skills()

    # Step 1: 提升 A 类 skills 到全局目录
    print(f"\n[Step 1] 提升 A 类 skills 到全局目录 ({len(PROMOTE_TO_GLOBAL)} 个候选):")
    promoted = 0
    for name in sorted(PROMOTE_TO_GLOBAL):
        if name not in global_skills:
            if promote_skill(name, dry_run):
                promoted += 1
    print(f"  → 本次提升: {promoted} 个")

    # Step 2: 为全局目录中所有 skills 创建 symlink 到 ~/.claude/skills/
    if not dry_run:
        global_skills = get_global_skills()  # 更新（提升后可能增加）

    all_global = global_skills | set(PROMOTE_TO_GLOBAL) if dry_run else global_skills
    claude_skills = get_claude_skills()

    # 排除已废弃的，排除 manage_skills.py 所在目录本身
    to_link = sorted(all_global - set(DEPRECATED) - {"_external_repos"})
    print(f"\n[Step 2] 创建 ~/.claude/skills/ symlinks ({len(to_link)} 个目标):")
    linked = 0
    for name in to_link:
        if name not in claude_skills:
            if create_symlink(name, dry_run):
                linked += 1
        else:
            pass  # 已存在，不重复输出
    print(f"  → 本次新建: {linked} 个")

    print(f"\n{'='*60}")
    print(f"完成。全局目录 skills 总数: {len(all_global)}")


def main():
    parser = argparse.ArgumentParser(description="Skills 跨工作区管理")
    parser.add_argument("--dry-run", action="store_true", help="预览，不实际执行")
    parser.add_argument("--apply", action="store_true", help="实际执行")
    parser.add_argument("--status", action="store_true", help="显示当前状态")
    parser.add_argument("--audit", action="store_true", help="只审计全局分类覆盖")
    args = parser.parse_args()

    if args.audit:
        g = get_global_skills()
        audit_global_categories(g)
        audit_readme_coverage(g)
    elif args.status:
        status()
    elif args.apply:
        apply(dry_run=False)
    else:
        apply(dry_run=True)
        print("\n[提示] 加 --apply 参数执行实际操作")


if __name__ == "__main__":
    main()
