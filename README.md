# b2b-lead-generation-gmaps-eda
Automated Google Maps web scraper and EDA project built with Python, PlayWright, Pandas, and Seaborn. Features raw data extraction, null handling, feature engineering, and market insights for local construction businesses in Armenia, Quindio, Colombia

## 1. Objective
This Python pipeline automates a web browser to scrape business data related to constructions companies from Google Maps, cleans and structures the raw datasets using Pandas, and performs Exploratory Data Analysis (EDA) with Matplotlib ans Seaborn to visualizate key market insights.

## 2. Tech Stack
This Python Script uses **Pandas** and **Numpy** for filtering and cleaning data from web scraping. **Matplotlib** and **Seaborn** for Exploratory Data Analysis (EDA) and Data Visualization. **SQLITE3** and **PlayWright** for scraping data from Google Maps web and fetching data and storing it in a local data base 

## 3. DashBoards Previews
<img width="1366" height="647" alt="Figure_1" src="https://github.com/user-attachments/assets/af1bb735-0249-4364-9bf9-837577ea5127" />


## 4. Results & Conclusions
### Key Findings
* **Website Presence vs. Rating:** Having a dedicated website does not guarantee a higher Google Maps rating. Both companies with and without websites cluster between **4.0 and 5.0 stars**. However, businesses without a website peak closer to **5.0**, while businesses with a website stabilize around **4.4**—a pattern largely driven by sample size and review volume rather than service quality[cite: 6, 11].
* **Review Volatility & Small-Sample Bias:** In this sample, companies with only **1 captured review** show extreme polarization (**1.0** or **5.0** stars), whereas businesses with `0` captured reviews still carry ratings ranging from **3.0 to 5.0**[cite: 8, 11]. This strong polarization produces a moderate negative correlation between `Rating` and `tiene_reviews` (**r = -0.59**)[cite: 9, 10, 11].
* **Digitalization Score (0–4) & Consistency:**
  * **Score 0 & 1:** Low digital footprint (mostly address or address + phone) with high ratings near **5.0**, though Score 1 introduces the first **1.0** outlier[cite: 11].
  * **Score 2 (Most Consistent Tier):** Represents the largest and most stable group, with a median rating around **4.4–4.5** and no ratings dropping below **3.8**[cite: 11].
  * **Score 3:** A small subset that drops sharply due to the **1.0** ratings from single-review entries, driving the overall negative correlation between `Rating` and `score_digital` (**r = -0.33**)[cite: 9, 10, 11].
* **Baseline Data Completeness:** **100%** of the scraped construction companies list a physical address (making `tiene_dir` constant across the dataset), while `tiene_web` and `tiene_tel` show a moderate positive correlation (**r = 0.56**), indicating that businesses investing in a website also tend to maintain updated phone contact information[cite: 9, 10, 11].

### Conclusions & Next Steps
* For local construction firms in Armenia, Quindío, **basic digital presence (address + phone + website) correlates more with reputation stability than with achieving a 5.0 rating**. Relying solely on raw Google Maps ratings can be misleading without considering review volume.
* **Limitations & Future Improvements:** The current analysis is based on a small sample of local listings and limited review extraction. Next steps include scaling the scraper with a two-phase URL collection approach, capturing exact review counts across all listings, and expanding the pipeline to other regions or B2B industries (e.g., real estate, clinics, or contractors across Colombia).
