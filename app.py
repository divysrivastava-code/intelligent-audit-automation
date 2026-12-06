import json
from pathlib import Path
import streamlit as st
from engine import evaluate

st.set_page_config(page_title="intelligent-audit-automation", layout="wide")
st.title("Intelligent Audit Automation")
st.caption("v0.1 · offline rule-based prototype")
st.warning("Use only synthetic or authorised data. Findings require human review.")
sample = Path(__file__).parent / "examples" / "sample.json"
raw = st.text_area("Assessment input (JSON)", sample.read_text(encoding="utf-8"), height=320)
if st.button("Evaluate"):
    try:
        data = json.loads(raw)
        findings = evaluate(data['records'], data['as_of'])
        st.metric("Findings", len(findings))
        if findings:
            st.dataframe(findings, hide_index=True)
        else:
            st.info("No findings under the implemented rules; this is not assurance.")
        st.download_button("Export findings", json.dumps(findings, indent=2), "findings.json", "application/json")
    except (ValueError, TypeError, KeyError, AttributeError) as exc:
        st.error(f"Invalid input: {exc}")
