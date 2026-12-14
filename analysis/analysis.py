import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_root = Path(__file__).resolve().parents[1]
input_path = project_root / "data" / "processed" / "test_survey_responses.csv"
output_dir = project_root / "output"
output_path = output_dir / "test_acceptance_comparison.png"

# Load the simulated test survey data without modifying it.
data = pd.read_csv(input_path)

missing_counts = data.isna().sum()
duplicate_rows = int(data.duplicated().sum())
duplicate_participant_ids = int(data["participant_id"].duplicated().sum())

ratings = data["acceptance_rating"]
rating_out_of_range = ratings.dropna().lt(1) | ratings.dropna().gt(5)
out_of_range_count = int(rating_out_of_range.sum())

group_counts = data["recommendation_type"].value_counts().reindex(
    ["community", "agent"], fill_value=0
)
group_results = data.groupby("recommendation_type")["acceptance_rating"].mean().reindex(
    ["community", "agent"]
)

print("Dataset provenance: SIMULATED TEST DATA, not real survey responses.")
print(f"Observations: {len(data)}")
print("Missing values by column:")
print(missing_counts.to_string())
print(f"Duplicate rows: {duplicate_rows}")
print(f"Duplicate participant IDs: {duplicate_participant_ids}")
print(f"Acceptance ratings outside 1-5: {out_of_range_count}")
print("Observations by group:")
print(group_counts.to_string())
print("Average acceptance rating by group:")
print(group_results.to_string())

# Visualize the two group averages.
output_dir.mkdir(parents=True, exist_ok=True)
ax = group_results.plot(kind="bar", figsize=(8, 5), color=["#4C78A8", "#F58518"])

plt.title("Average Acceptance Rating (Simulated Test Data)")
plt.xlabel("Recommendation Framing")
plt.ylabel("Average Acceptance Rating")
plt.ylim(0, 5)
plt.xticks(rotation=0)

for i, value in enumerate(group_results):
    if pd.notna(value):
        plt.text(i, value + 0.1, f"{value:.2f}", ha="center")

plt.tight_layout()
plt.savefig(output_path, dpi=150)
plt.close()

print(f"Chart saved to: {output_path}")