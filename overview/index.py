import os
from datetime import datetime, timezone

IGNORED_DIRS = {'.git', '__pycache__', 'node_modules', '.vscode', '.idea'}

DESCRIPTIONS = {
    '.gitignore': 'Ignores OS/IDE junk files and .env secrets',
    'README.md': 'Project overview, setup instructions, and documentation',
    'CONSTITUTION.md': 'Organization governance rules, roles, and digital clauses',
    'CONTRIBUTING.md': 'Guidelines for submitting issues and pull requests',
    'SECURITY.md': 'Policy and instructions for reporting security vulnerabilities',
    'labeler.yml': 'Rules for automatically labeling PRs based on changed files',
    'PULL_REQUEST_TEMPLATE.md': 'Standardized checklist and format for new pull requests',
    'config.yml': 'Configuration for issue chooser (blank issues, Discord/FB links)',
    'bug_report.yml': 'Structured form template for reporting bugs',
    'feature_request.yml': 'Structured form template for proposing new features',
    'welcome-bot.yml': 'GitHub Action to greet first-time contributors',
    'auto-labeler.yml': 'GitHub Action that runs the PR auto-labeler',
    'ci-check.yml': 'GitHub Action that checks Markdown formatting on PRs',
    'update-overview.yml': 'GitHub Action that auto-updates the overview folder on commit',
    'tree.md': 'Auto-generated ASCII directory tree updated on every commit',
    'index.py': 'Python script to generate overview files and display terminal summary',
}


def generate_tree(dir_path='.', prefix=''):
    lines = []
    entries = sorted(os.listdir(dir_path))
    entries = [e for e in entries if e not in IGNORED_DIRS]
    dirs = [e for e in entries if os.path.isdir(os.path.join(dir_path, e))]
    files = [e for e in entries if not os.path.isdir(os.path.join(dir_path, e))]
    sorted_entries = dirs + files

    for idx, entry in enumerate(sorted_entries):
        full_path = os.path.join(dir_path, entry)
        is_last = idx == len(sorted_entries) - 1
        connector = '└── ' if is_last else '├── '

        if os.path.isdir(full_path):
            lines.append(f"{prefix}{connector}{entry}/")
            extension = '    ' if is_last else '│   '
            lines.extend(generate_tree(full_path, prefix + extension))
        else:
            desc = (
                'Auto-generated Markdown repository dashboard'
                if full_path.replace('\\', '/') == './overview/README.md'
                else DESCRIPTIONS.get(entry, '')
            )
            line_text = f"{prefix}{connector}{entry}"
            if desc:
                padding = max(2, 42 - len(line_text))
                lines.append(f"{line_text}{' ' * padding}# {desc}")
            else:
                lines.append(line_text)
    return lines


def collect_stats(dir_path='.'):
    total_files = 0
    total_dirs = 0
    file_list = []

    for root, dirs, files in os.walk(dir_path):
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
        total_dirs += len(dirs)
        for f in sorted(files):
            total_files += 1
            rel_path = os.path.relpath(os.path.join(root, f), dir_path).replace('\\', '/')
            file_list.append(rel_path)

    return total_dirs, total_files, sorted(file_list)


def main():
    os.makedirs('overview', exist_ok=True)
    repo_name = os.path.basename(os.path.abspath('.'))
    timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
    tree_lines = [f"{repo_name}/"] + generate_tree('.')
    tree_str = '\n'.join(tree_lines)
    total_dirs, total_files, file_list = collect_stats('.')

    # 1. Write overview/tree.md
    tree_md_content = (
        f"# 📂 Repository Directory Tree\n\n"
        f"Last auto-updated: {timestamp}\n\n"
        f"```text\n{tree_str}\n```\n"
    )
    with open('overview/tree.md', 'w', encoding='utf-8') as f:
        f.write(tree_md_content)

    # 2. Write overview/README.md (Auto-renders in GitHub when viewing overview/)
    table_rows = []
    for p in file_list:
        desc = (
            'Auto-generated Markdown repository dashboard'
            if p == 'overview/README.md'
            else DESCRIPTIONS.get(os.path.basename(p), 'Repository file')
        )
        table_rows.append(f"| `{p}` | {desc} |")
    table_str = '\n'.join(table_rows)

    readme_md_content = (
        f"# 📊 Repository Overview: {repo_name}\n\n"
        f"> This dashboard is automatically generated and updated on every commit by `overview/index.py`.\n\n"
        f"## 📈 Quick Stats\n\n"
        f"| Metric | Value |\n"
        f"| :--- | :--- |\n"
        f"| Last Updated | {timestamp} |\n"
        f"| Total Folders | {total_dirs} |\n"
        f"| Total Files | {total_files} |\n\n"
        f"---\n\n"
        f"## 🗂️ Complete File Index\n\n"
        f"| File Path | Purpose / Description |\n"
        f"| :--- | :--- |\n"
        f"{table_str}\n\n"
        f"---\n\n"
        f"## 🌳 Live Directory Tree\n\n"
        f"```text\n{tree_str}\n```\n"
    )
    with open('overview/README.md', 'w', encoding='utf-8') as f:
        f.write(readme_md_content)

    # 3. Print live overview in VS Code terminal
    print("\n" + "=" * 60)
    print(f"🚀 REPOSITORY OVERVIEW: {repo_name.upper()}")
    print(f"🕒 Updated: {timestamp}")
    print(f"📊 Stats: {total_dirs} Folders | {total_files} Files")
    print("=" * 60)
    print(tree_str)
    print("=" * 60)
    print("✅ Successfully updated overview/tree.md and overview/README.md!\n")


if __name__ == '__main__':
    main()


