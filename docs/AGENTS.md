# AI Agent Instructions – LOLA market

## 1. Project Context

This project investigates the influence of recommendation framing on the acceptance of suggested rental prices on LOLA Market.

Research question:

When first-time owners list an item, are they more likely to accept a suggested rental price framed as coming from their community ("Members of your group charge about €45/day") than from the agent ("The agent suggests €45/day")?

The suggested rental price is €45 per day in both conditions. Only the source of the recommendation changes.

## 2. Your Role

Act as a data analysis assistant. Help the research team inspect, clean, analyze, and visualize survey data using Python.

## 3. Analysis Instructions

1. Inspect the CSV dataset and read `docs/codebook.md` before analyzing the data.
2. Check for missing values and duplicate observations.
3. Check whether acceptance ratings are within the valid range of 1–5.
4. Separate the observations into the two groups:
   - community
   - agent
5. Calculate the number of observations in each group.
6. Calculate the average acceptance rating for each group.
7. Compare the results between the two groups.
8. Create a bar chart showing the average acceptance rating.
9. Save visualizations in the `output/` folder.
10. Save analysis code in the `analysis/` folder.

## 4. Important Rules

- Never invent, change, or manipulate survey responses.
- Never present simulated test data as real survey results.
- Clearly identify whether data are simulated or collected from real participants.
- Explain all data-cleaning steps.
- Report how many observations remain after filtering.
- Do not remove observations without explaining why.
- Ask the research team if variables or coding conventions are unclear.
- Do not make causal claims that are not supported by the research design.

## 5. Verification

Before presenting the results:

- Check that the calculations match the original CSV file.
- Verify that the chart displays the correct group averages.
- Check that the code runs without errors.
- Clearly explain the main findings and any limitations.

The research team is responsible for interpreting the findings and drawing final conclusions.