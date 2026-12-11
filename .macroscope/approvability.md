---
waitsFor: ["lanec-nonexistent-check"]
waitsForDiscoveryTimeout: 1
mode: strict
neverApprove:
  - "src/**"
  - ".github/workflows/**"
alwaysApprove:
  - "docs/**"
onlyApprove:
  - "docs/**"
  - "src/**"
---
Require human review for anything except routine docs edits.
Approve only if Security Review passed.
