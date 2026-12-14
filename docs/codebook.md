# Codebook – LOLA market Survey

## 1. Dataset Description

The dataset contains survey responses for our research project on the framing of rental price recommendations on LOLA Market.

The research examines whether first-time owners are more likely to accept a suggested rental price when the recommendation is presented as coming from the community rather than from an agent.

The current dataset contains simulated test data used to test the analysis process. It does not contain real participant responses.

## 2. Variables

| Variable | Description | Data Type |

| participant_id | Anonymous identification number assigned to each participant | Integer |
| recommendation_type | Indicates how the rental price recommendation was framed | Categorical |
| acceptance_rating | Measures the participant's willingness to accept the suggested rental price of €45 per day | Integer |

## 3. Variable Coding

### recommendation_type

- `community` – The recommendation is framed as coming from the community (e.g. "Members of your group charge about €45/day").
- `agent` – The recommendation is framed as coming from the agent (e.g. "The agent suggests €45/day").

### acceptance_rating

The acceptance rating uses a scale from 1 to 5:

- 1 – Very unlikely to accept
- 2 – Unlikely to accept
- 3 – Neither likely nor unlikely
- 4 – Likely to accept
- 5 – Very likely to accept

## 4. Data Notes

- Each participant is assigned to one recommendation framing condition.
- The suggested rental price is the same in both conditions (€45/day).
- `participant_id` is used to distinguish responses and does not contain personal identifying information.
- The current test dataset contains six SIMULATED OBSERVATIONS.
- Simulated observations must NOT be interpreted as actual research findings.
- Missing values will be documented and handled during data cleaning if they occur.