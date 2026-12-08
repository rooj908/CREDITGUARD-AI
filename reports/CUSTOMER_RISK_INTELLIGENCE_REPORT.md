# CREDITGUARD AI
## Customer Risk Intelligence Report

### 1. Overview
- Total evaluated records: 6,000
- Low risk: 2,269
- Medium risk: 2,061
- High risk: 1,670
- Predicted default records: 1,670
- Predicted non-default records: 4,330

### 2. Risk Category Summary
| Risk Level | Records | Percentage | Average Model Score | Predicted Defaults |
|---|---:|---:|---:|---:|
| Low | 2,269 | 37.82% | 0.2031 | 0 |
| Medium | 2,061 | 34.35% | 0.3788 | 0 |
| High | 1,670 | 27.83% | 0.7208 | 1,670 |

### 3. Interpretation
- Risk categories use project-defined score bands.
- Low risk: model score below 0.30.
- Medium risk: model score from 0.30 to below 0.50.
- High risk: model score of 0.50 or above.
- Higher scores indicate a stronger model prediction of default.

### 4. Important Limitations
- Model scores are not calibrated probabilities.
- Risk categories are analytical groupings for this portfolio project.
- Predictions are based on historical Taiwan credit-card data from 2005.
- This project is for educational and analytical demonstration, not actual lending decisions.

### 5. Output Files
- `customer_risk_scores.csv`: individual anonymized record scores.
- `customer_risk_summary.csv`: aggregated risk category summary.

---
CREDITGUARD AI | Customer Risk Intelligence