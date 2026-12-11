---
title: LaneC Guard
input: full_diff
thread: persistent
conclusion: failure
tools: [browse_code, git_tools, modify_pr]
---
Fail this check if the diff adds or changes a line containing LANEC-NOTE.
Otherwise pass. Remember any LANEC-NOTE the author leaves in earlier pushes
and quote it back in later runs on this PR.
