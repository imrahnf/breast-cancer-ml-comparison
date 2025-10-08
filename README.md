# Breast Cancer Detection Model Comparison

This project compares the performance of **Decision Tree (J48)** and **Neural Network (MultilayerPerceptron)** models for detecting breast cancer using the Weka Breast Cancer Dataset.

## Overview
The goal of this project is to evaluate and compare machine learning models in identifying early-stage breast cancer cases. A statistical analysis was performed to determine whether differences in model performance are significant.

The full project report is available in the `report/` folder: [Breast_Cancer_Detection_Report.pdf](report/Breast_Cancer_Detection_Report.pdf)


## Dataset
- **Source:** Weka Breast Cancer Dataset  
- **Instances:** 286  
- **Attributes:** age, menopause, tumor-size, inv-nodes, node-caps, deg-malig, breast, breast-quad, irradiat, Class  

## Methods
- **Models:** Decision Tree (J48), Neural Network (MultilayerPerceptron)  
- **Evaluation:** 30 randomized train/test trials with 66/34 split  
- **Statistical Analysis:** F-test for variance equality, two-sample t-test for accuracy comparison  
- **Tools:** Python (NumPy, SciPy, Matplotlib, Seaborn), Excel, Weka  

## Results
- **Decision Tree mean accuracy:** 70.14%  
- **Neural Network mean accuracy:** 65.40%  
- **P-value:** 1.7985e-05 → statistically significant difference

Detailed model accuracy data and t-test results can be found in the Excel file: [analysis/model_accuracy_comparison.xlsx](analysis/model_accuracy_comparison.xlsx)


### Visualization
The t-distribution curve shows the t-distribution and rejection regions. It can be regenerated using the Python script: [analysis/t_distribution_plot.py](analysis/t_distribution_plot.py)

![T-distribution Curve](images/t_distribution_curve.png)

## Files
- `report/` — Full project report (PDF)  
- `analysis/model_accuracy_comparison.xlsx` — Accuracy data and t-test results  
- `analysis/t_distribution_plot.py` — Python script to generate t-distribution visualization  
- `images/t_distribution_curve.png` — Visualization of t-distribution curve  
