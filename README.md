# Job Board Application Analytics

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

An end-to-end data analytics project evaluating job application performance, recruitment conversion, application completion and employer responsiveness using synthetic job board data.

**Project Type:** Data Analytics Technical Assessment  
**Analysis Period:** July – September 2026  
**Domain:** Recruitment Analytics  
**Dataset:** 1,206 application records

---

## 1. Project Overview

This project analyzes three months of job application data from a student-focused job board to uncover actionable insights that support recruitment planning and improve the applicant experience.

The analysis focuses on acquisition channel effectiveness, application completion behavior and employer response performance across paid and unpaid opportunities.

The project follows a reproducible workflow covering data validation, cleaning, exploratory analysis, statistical comparison, visualization and business recommendations.

## 2. Business Objectives

- Identify which acquisition source generates the highest number of hires per 100 applications.
- Evaluate whether acquisition channel performance varies across role categories.
- Measure the relationship between application completion and shortlisting.
- Compare employer response times between paid and unpaid opportunities.
- Identify actionable opportunities to improve recruitment outcomes.

## 3. Key Performance Indicators

| Metric | Result |
|---|---:|
| Original records | 1,206 |
| Valid application records | 1,200 |
| Duplicate records removed | 6 |
| Highest-converting source | Referral |
| Referral hires per 100 applications | 10.74 |
| Completed application shortlist rate | 48.39% |
| Incomplete application shortlist rate | 9.28% |
| Paid roles median response time | 3 days |
| Unpaid roles median response time | 7 days |

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and aggregation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| CSV | Dataset and analytical output storage |
| Git and GitHub | Version control and documentation |
| Markdown | Project documentation |

## 5. Dataset Description

The dataset contains synthetic application-level recruitment records. No real personal information is used.

| Column | Description |
|---|---|
| application_id | Unique application identifier |
| applied_on | Application submission date |
| role_category | Job category |
| work_mode | Remote, hybrid or on-site |
| stipend_inr_month | Monthly stipend in INR |
| source | Application acquisition channel |
| steps_done | Number of completed application steps |
| shortlisted | Shortlisting status |
| interviewed | Interview status |
| hired | Hiring status |
| days_to_first_reply | Days until the first employer response |

### Role Categories

- Software
- Data
- Design
- Marketing
- Finance
- Operations

### Acquisition Channels

- Search
- Social
- Email
- Referral
- College

**Dataset:** [Original application dataset](data/job-board-applications.csv)

## 6. Analytical Workflow

```mermaid
flowchart TD
    A[Raw Application Dataset] --> B[Data Inspection]
    B --> C[Data Cleaning]
    C --> D[Data Validation]
    D --> E[Exploratory Analysis]
    E --> F[Source Performance]
    E --> G[Application Completion]
    E --> H[Employer Response Analysis]
    F --> I[Business Insights]
    G --> I
    H --> I
    I --> J[Visualization and Report]
    J --> K[Management Recommendation]
```

## 7. Data Cleaning and Validation

Data quality checks were performed before calculating business metrics.

| Data Quality Check | Treatment |
|---|---|
| Duplicate records | Removed six exact duplicates |
| Application identifiers | Validated uniqueness |
| Work-mode labels | Standardized inconsistent labels |
| Missing acquisition sources | Classified as Unknown |
| Missing reply times | Preserved as no reply |
| Application dates | Validated against the analysis period |
| Application steps | Validated against the 0–4 range |
| Stipend values | Checked for invalid negative values |
| Recruitment outcomes | Validated outcome labels and funnel consistency |

Missing response times were not replaced with zero, because a missing reply is different from an immediate reply.

Unknown acquisition sources were retained for reconciliation but excluded from acquisition channel rankings.

**Cleaning summary:** [Data Cleaning Audit](output/cleaning_audit.csv)

---

## 8. Business Analysis and Results

### Question 1: Which source brings the most hires per 100 applications?

Acquisition effectiveness was measured using:

**Hire Conversion Rate = (Total Hires / Total Applications) × 100**

| Acquisition Source | Hires per 100 Applications |
|---|---:|
| Referral | 10.74 |
| Email | 8.13 |
| Search | 5.69 |
| College | 3.37 |
| Social | 2.33 |

### Key Insights

- Referral generates the highest overall hiring conversion rate.
- Email is the second-highest converting acquisition source.
- Search generates the highest absolute number of hires, with 25 successful hires.
- Social has the lowest observed hiring conversion rate.
- The most effective acquisition source varies across role categories.

### Best-Performing Source by Role

| Role Category | Best Source | Hires per 100 Applications |
|---|---|---:|
| Software | Email | 11.36 |
| Data | Search | 7.41 |
| Design | Referral | 23.08 |
| Marketing | Referral | 22.22 |
| Finance | Search | 2.94 |
| Operations | College | 20.00 |

**Business interpretation:** A single acquisition strategy should not be applied across every role category. Channel performance should be evaluated alongside application volume and sample size.

[Source Performance](output/source_performance.csv) | [Role-Level Analysis](output/source_by_role.csv)

---

### Question 2: Does completing all four steps improve shortlisting?

Applications were divided into two groups:

- Complete applications: all four steps completed.
- Incomplete applications: zero to three steps completed.

**Shortlisting Rate = (Shortlisted Applications / Total Applications) × 100**

| Metric | Complete | Incomplete |
|---|---:|---:|
| Applications | 403 | 797 |
| Shortlisted | 195 | 74 |
| Shortlisting rate | 48.39% | 9.28% |

### Key Findings

- Absolute shortlisting rate difference: **39.10 percentage points**
- Relative shortlisting rate: **5.21 times**
- Applicants completing all four steps are substantially more likely to be shortlisted.

### Data Visualization

![Application Completion and Shortlisting Analysis](output/shortlist_chart.png)

The visualization demonstrates the strong observed association between application completion and shortlisting outcomes.

However, this relationship does not establish that completing additional steps directly causes improved shortlisting.

[Detailed Completion Analysis](output/completion_shortlisting.csv)

---

### Question 3: How quickly do paid and unpaid roles respond?

Applications were classified into two groups based on monthly stipend:

- Paid roles: stipend greater than zero.
- Unpaid roles: stipend equal to zero.

Response time statistics were calculated using applications with observed replies. No-reply percentages were calculated using all applications in each group.

| Metric | Paid Roles | Unpaid Roles |
|---|---:|---:|
| Applications | 734 | 466 |
| Received replies | 638 | 328 |
| Average response time | 3.22 days | 7.63 days |
| Median response time | 3 days | 7 days |
| No reply | 96 | 138 |
| No-reply rate | 13.08% | 29.61% |

### Key Findings

- Paid roles respond four days faster based on median response time.
- Unpaid roles have a higher no-reply rate.
- The no-reply rate difference is approximately 16.53 percentage points.
- The observed difference is large enough to justify testing an employer response improvement initiative.

[Employer Response Analysis](output/reply_by_pay.csv)

---

## 9. Business Recommendation

Introduce a pilot employer response reminder for unpaid opportunities during the next month.

The reminder should encourage employers to provide timely application updates and reduce the number of applicants left without a response.

Evaluate the pilot using:

- Employer response rate
- Median time to first reply
- No-reply percentage
- Application age at the observation cutoff

Compare the pilot against a suitable control group using a consistent follow-up period.

## 10. Analytical Methodology

The project uses descriptive statistical analysis, grouped aggregations, conversion rate comparisons and recruitment outcome evaluation.

Additional methodological considerations include:

- Application-level denominators for conversion metrics.
- Role-level segmentation to identify differences in acquisition effectiveness.
- Median response time to reduce sensitivity to extreme values.
- Separate measurement of response speed and response availability.
- Illustrative confidence intervals for differences in proportions.
- No unsupported imputation of missing recruitment outcomes.

## 11. Project Structure

```text
Job_Board_Analytics_Assessment/
│
├── data/
│   └── job-board-applications.csv
│
├── output/
│   ├── analysis_output.txt
│   ├── cleaned_applications.csv
│   ├── cleaning_audit.csv
│   ├── completion_shortlisting.csv
│   ├── reply_by_pay.csv
│   ├── role_winners.csv
│   ├── shortlist_chart.png
│   ├── source_by_role.csv
│   └── source_performance.csv
│
├── analysis.py
├── manager_note.md
├── report.pdf
├── requirements.txt
└── README.md
```

## 12. Installation and Execution

### Prerequisites

- Python 3.10 or above
- Git
- Python package manager (pip)

### Step 1: Download the repository

Download and extract the repository using the GitHub Code menu, or clone it using its repository URL.

### Step 2: Navigate to the project directory

```bash
cd Job_Board_Analytics_Assessment
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Execute the analysis

```bash
python analysis.py
```

### Step 5: Save the console output

```bash
python analysis.py > output/analysis_output.txt
```

The analysis script regenerates the cleaned dataset, analytical tables and visualization in the output directory.

## 13. Project Deliverables

| Deliverable | Description |
|---|---|
| [Python Analysis](analysis.py) | Reproducible analytical workflow |
| [Original Dataset](data/job-board-applications.csv) | Supplied synthetic application records |
| [Cleaned Dataset](output/cleaned_applications.csv) | Validated application records |
| [Cleaning Audit](output/cleaning_audit.csv) | Data quality documentation |
| [Execution Output](output/analysis_output.txt) | Calculated analytical results |
| [Visualization](output/shortlist_chart.png) | Application completion comparison |
| [Manager's Note](manager_note.md) | Executive summary and recommendation |
| [Final Report](report.pdf) | Complete assessment report |

## 14. Data Limitations

- The dataset is synthetic and may not represent real recruitment behavior.
- Some source and role combinations contain small sample sizes.
- Application-level records do not identify repeated applicants or employers.
- The observation cutoff for employer replies is unknown.
- Applications without replies may receive responses later.
- Observed relationships do not establish causation.
- Missing acquisition sources limit complete channel attribution.

The results should therefore be interpreted as descriptive findings rather than definitive causal evidence.

## 15. Reproducibility

The original dataset, analytical code, dependency file and generated outputs are included in this repository.

Running the analysis script against the supplied dataset reproduces the analytical results without requiring external APIs, credentials or additional datasets.

## 16. AI Usage Disclosure

ChatGPT assisted in generating the Python analysis, data validation workflow, visualization, analytical report, management note and project documentation.

The original synthetic dataset was used as the basis for the calculations. The generated analysis was executed and checked in the assistant environment.

No independent applicant-authored modifications or verification are claimed here.

## 17. Conclusion

This project demonstrates how recruitment data can be transformed into actionable business insights through a structured and reproducible data analytics workflow.

The analysis identifies referral as the highest-converting acquisition source, a strong association between application completion and shortlisting, and a substantial employer response gap between paid and unpaid opportunities.

These findings provide a foundation for improving acquisition strategies, application experiences and employer responsiveness.

---

**Data Analytics | Python | Statistical Analysis | Data Visualization | Business Intelligence**

Prepared as an anonymous technical assessment using synthetic data.
