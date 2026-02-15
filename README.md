
# 🚀 NASA Neo-Analysis: Asteroid Trajectory & Hazard Exploration

A Python-based analytical designed to process NASA’s Near-Earth Object (NEO) dataset. This project goes beyond basic data loading, implementing **statistical inference**, **vectorized data cleaning**, and **multi-variate visualization** to identify patterns in celestial bodies.

## 🛠 Core Tech Stack

* **Pandas:** Leveraged for high-performance data manipulation, datetime parsing, and complex boolean masking.
* **Matplotlib:** Utilized for distribution analysis (histograms), categorical composition (pie charts), and trend visualization.
* **SciPy (Stats):** Employed for **Linear Regression** and **Hypothesis Testing** to validate correlations between physical asteroid properties.

---

## 🌟 Key Engineering Highlights

### 1. Statistical Rigor (The "Stand-Out" Feature)

Unlike basic analysis scripts, this project validates findings using **p-value significance**. In the Linear Regression module (`plt_linear_motion_magnitude`), the code performs a correlation check between "Miss Distance" and "Velocity," ensuring a trend is only visualized if it meets the scientific threshold of .

### 2. Robust Data Integrity (ETL)

The ingestion engine includes a tiered `try-except` block to handle `FileExistsError`, `FileNotFoundError`, and general exceptions, ensuring the pipeline doesn't crash during production-level data shifts.

### 3. Advanced Data Masking

The project implements chronological filtering, specifically isolating "Close Approach" events occurring after the year 2000. This demonstrates the ability to handle **Time-Series data** and **Datetime objects** in Pandas.

---

## 📊 Analytical Insights Provided

The suite performs several critical computations to categorize deep-space threats:

* **Hazard Assessment:** A percentage-based breakdown of hazardous vs. non-hazardous objects.
* **Orbital Frequency:** Identifies the most common "Orbit IDs" to understand asteroid clusters.
* **Size Distribution:** Uses mean-based filtering to isolate asteroids with a diameter larger than the population average.
* **Proximity Mapping:** Extracts the "Closest to Earth" records based on minimum miss-distance in kilometers.

---

## 📈 Visualizations Included

1. **Diameter Distribution:** 100-bin histogram showing the frequency of asteroid sizes.
2. **Intersection Analysis:** Histogram of the "Minimum Orbit Intersection" parameter.
3. **Hazard Composition:** A pie chart representing the distribution of "Potentially Hazardous" labels.
4. **Kinetic Correlation:** A scatter plot with a **Linear Regression line** mapping distance against speed.

---

## 🚀 How to Run

1. Ensure `nasa.csv` is in the root directory.
2. Install dependencies: `pip install pandas matplotlib scipy`
3. Execute the script to generate statistical reports and visual plots.

---
