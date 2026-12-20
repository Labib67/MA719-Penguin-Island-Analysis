# MA719-Penguin-Island-Analysis

**Research Question**

Do penguins on one island differ from those on another —
and is that really an island effect?


# **Objective**

The main objective of this assignment is to find out whether the average body mass of penguins is different across the three different Islands (Biscoe, Dream, and Torgersen). Furthermore, investigate whether the difference in body mass is due to differences in the Island effects they live on or differences in species composition. So, to conduct an accurate analysis, we compare the weights of the three species across the islands and examine only the Adelie penguin's weight, as this species roams across every island.

 # **Data source**

The MA719 Programming for Data Scientists lab penguin CSV supplied by the University of Essex lecturer on Moodle. The original dataset contains 140 observations.
After data cleaning, 137 observations remain.


# Variables Used

1. body_mass_g, 
2. island
3. species

# Project Files

| File | Description |
| --- | --- |
| MA719_Penguin_Island_Analysis.ipynb | Data analysis and visualisation |
| penguins.csv | Original dataset |
| functions.py | Custom Python functions |
| test_penguins.py | Three pytest tests |
| README.md | Project overview |

## Main Findings

The difference in average body mass between the highest
and lowest island averages decreased from 1046.31 g to
230.32 g when comparing only Adelie penguins.

This represents a reduction of 77.99%; this means that
species composition plays an important role in explaining
the observed differences.

The island effect becomes substantially smaller when we observe only the Adelie penguin, holding the other two penguin species constant.t
