# 📂 Repository Directory Tree

Last auto-updated: 2026-12-22 06:40:27 UTC

```text
dev-community/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.yml                # Structured form template for reporting bugs
│   │   ├── config.yml                    # Configuration for issue chooser (blank issues, Discord/FB links)
│   │   └── feature_request.yml           # Structured form template for proposing new features
│   ├── workflows/
│   │   ├── auto-labeler.yml              # GitHub Action that runs the PR auto-labeler
│   │   ├── ci-check.yml                  # GitHub Action that checks Markdown formatting on PRs
│   │   ├── update-overview.yml           # GitHub Action that auto-updates the overview folder on commit
│   │   └── welcome-bot.yml               # GitHub Action to greet first-time contributors
│   ├── PULL_REQUEST_TEMPLATE.md          # Standardized checklist and format for new pull requests
│   ├── SECURITY.md                       # Policy and instructions for reporting security vulnerabilities
│   └── labeler.yml                       # Rules for automatically labeling PRs based on changed files
├── overview/
│   ├── README.md                         # Auto-generated Markdown repository dashboard
│   ├── index.py                          # Python script to generate overview files and display terminal summary
│   └── tree.md                           # Auto-generated ASCII directory tree updated on every commit
├── test/
│   └── workflow.md
├── .gitignore                            # Ignores OS/IDE junk files and .env secrets
├── CONSTITUTION.md                       # Organization governance rules, roles, and digital clauses
├── CONTRIBUTING.md                       # Guidelines for submitting issues and pull requests
└── README.md                             # Project overview, setup instructions, and documentation
```
