# Contributing without exposing personal information

This is a public repository. Use synthetic examples and remove personal names,
personal email addresses, local home-directory paths, and account identifiers
from sample data, screenshots, logs, fixtures, and documentation before pushing.

Use the GitHub no-reply address shown in your GitHub email settings for local
commits and automated writers. Set it per checkout so unrelated repositories
keep their existing configuration:

```sh
git config --local user.email "YOUR_GITHUB_NOREPLY_ADDRESS"
git config --local user.name "YOUR_PUBLIC_DISPLAY_NAME"
git log -1 --format='author: %an <%ae>%ncommitter: %cn <%ce>'
```

Check both author and committer locally before pushing. Review the staged diff
and any generated artifacts. Don't paste real personal information into issues,
pull requests, or test inputs. A new commit can clean up the current files but
does not remove information from older commits, forks, or cached copies.
