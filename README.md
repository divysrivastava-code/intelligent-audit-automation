# intelligent-audit-automation

Independent open-source v0.1 prototype.

Check synthetic access records for active terminated users, unapproved privileged access, example segregation-of-duties conflicts, missing evidence references and overdue or invalid review dates. This is illustrative screening, not proof of control effectiveness or a complete ITGC audit. Input completeness and source accuracy require independent validation.

## Run locally

Requires Python 3.10+.

```sh
git clone https://github.com/divysrivastava-code/intelligent-audit-automation.git
cd intelligent-audit-automation
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Load or edit the bundled synthetic JSON sample in the dashboard, evaluate and download findings.

## Tests

```sh
python -m unittest discover -s tests -v
```

See [methodology](docs/methodology.md) and [sample](examples/sample.json). No paid AI API required. Contributions welcome. Never submit confidential employer or client data.

MIT license.
