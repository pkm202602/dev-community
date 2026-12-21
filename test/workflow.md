```mermaid
flowchart TD
    %% Triggers
    Start([Developer Activity in dev-community]) --> Event{{GitHub Event Trigger}}

    %% Branch 1: Push / Commit Flow
    Event -->|Push to main / pull-req| PathCheck{{Ignored Path?<br/>overview/tree.md or README.md}}
    PathCheck -->|Yes - Skip CI| StopLoop([End - Prevents Infinite Loop])
    PathCheck -->|No - Code/Doc Changed| RunOverview[Trigger update-overview.yml]
    
    RunOverview --> PyExec[Run python overview/index.py]
    PyExec --> ScanRepo[Scan Folders & Files<br/>Ignore .git, __pycache__, etc.]
    ScanRepo --> GenFiles[Overwrite overview/tree.md<br/>& overview/README.md]
    GenFiles --> AutoCommit[Git Commit & Push<br/>with skip ci tag]
    AutoCommit --> DonePush([Overview Dashboard Updated])

    %% Branch 2: Pull Request Flow
    Event -->|Pull Request Opened / Updated| PRCheck{{First-Time Contributor?}}
    PRCheck -->|Yes| WelcomeBot[welcome-bot.yml<br/>Posts Greeting Comment]
    PRCheck -->|No / After Greeting| ParallelPR[Run PR Automations]
    WelcomeBot --> ParallelPR

    ParallelPR --> Labeler[auto-labeler.yml<br/>Reads .github/labeler.yml]
    Labeler --> ApplyLabels[Apply Labels:<br/>frontend, backend, docs,<br/>automation, or overview]

    ParallelPR --> CICheck[ci-check.yml<br/>Validate Markdown Formatting]
    CICheck --> MergeReady{{Checks Pass?}}
    MergeReady -->|Yes| Ready([Ready for Review & Merge])
    MergeReady -->|No| FixPR([Fix Formatting & Push Again])
```
