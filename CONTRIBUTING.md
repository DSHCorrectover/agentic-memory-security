# Contributing

Start with an issue describing the isolation property, fixture, expected result and limitations. Submit changes via a feature branch and pull request. Run python -m unittest discover -s tests -v before submission.

Use synthetic canaries and authorized local targets only. Include positive persistence controls and a deliberately faulty fixture for new checks. Never include real credentials, private memory or customer data. Report suspected real-world vulnerabilities privately to the affected vendor.

Research contributions should distinguish demonstrated results from hypotheses. Contributions are under Apache-2.0.
