# vex-demo-app

A deliberately tiny notes service used to demonstrate **VEX Reviewer** (CSCI 599 capstone). It is not a real product.

Two prepared pull requests add the same package with the same known vulnerability (PyYAML 5.3.1, CVE-2020-14343):

- `import-uploaded-yaml` reads **user-uploaded** YAML with `yaml.full_load`, which the vulnerability affects.
- `bundled-yaml-settings` reads the app's **own** settings file with `yaml.safe_load`, which it does not.

VEX Reviewer investigates each pull request, a human decides in Slack, and the pull request's "VEX review" check turns green or red.
Do not use PyYAML 5.3.1 in real code.
