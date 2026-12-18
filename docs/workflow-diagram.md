# Repository Workflow Diagram

```mermaid
flowchart TD
    A[Developer creates feature branch] --> B[Edit and commit changes]
    B --> C[Push feature branch]
    C --> D[Open Pull Request to main]
    D --> E[GitHub Actions CI runs]
    E -->|Fail| F[Fix issues and push updates]
    F --> E
    E -->|Pass| G[Review and approval]
    G --> H[Merge to protected main]
    H --> I[Create release tag v1.0.0]
