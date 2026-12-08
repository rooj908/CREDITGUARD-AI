from pathlib import Path

p = Path("reports/LOGISTIC_REGRESSION_REPORT.md")
text = p.read_text(encoding="utf-8")

text = text.replace(
    "- Final test data remains reserved for final evaluation.",
    "- The original 6,000-record test set was used once for an initial Logistic Regression baseline evaluation before validation-based model selection. It must therefore not be described as completely untouched."
)

text = text.replace(
    "- Perform final evaluation on the untouched test dataset.",
    "- Perform final evaluation with the test-set usage limitation clearly disclosed."
)

text = text.replace(
    "### 8. Limitations",
    "### 8. Limitations\n- The original test set was used for an initial Logistic Regression baseline evaluation. This is a test-set exposure limitation and must be disclosed in final reporting."
)

p.write_text(text, encoding="utf-8")

p = Path("reports/MODEL_COMPARISON_REPORT.md")
text = p.read_text(encoding="utf-8")

text = text.replace(
    "- Final test data remains untouched.",
    "- The original test set was previously used for an initial Logistic Regression baseline evaluation. Final reporting must disclose this exposure."
)

p.write_text(text, encoding="utf-8")

print("REPORT AUDIT CORRECTIONS COMPLETED")
print("Updated: reports/LOGISTIC_REGRESSION_REPORT.md")
print("Updated: reports/MODEL_COMPARISON_REPORT.md")
