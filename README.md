# 🛒 Brazilian E-Commerce Data Analysis

## 📌 Overview

This project analyzes a Brazilian e-commerce dataset to uncover insights on sales performance, delivery efficiency, and customer satisfaction.

The goal is to simulate a real-world business scenario by transforming raw transactional data into actionable insights using SQL and Power BI.

---

## 📊 Dashboard Preview

![Dashboard](dashboard/dashboard.png)

---

## 🎯 Objectives

* Identify top-selling and most profitable product categories
* Analyze revenue trends over time
* Explore customer distribution geographically
* Evaluate delivery performance (on-time vs late)
* Segment customers based on order behavior (one-time vs regular)
* Understand the impact of delivery delays on customer reviews

---

## 🧰 Tools & Technologies

* **Kaggle Dataset** – Brazilian E-commerce Public Dataset
* **Python** – Data cleaning and preprocessing
* **SQL (PostgreSQL)** – Data validation and exploratory data analysis
* **Power BI** – Data visualization and dashboarding

---

## 🗂️ Dataset

Source: Brazilian E-commerce Dataset (Olist)

The dataset contains:

* Orders
* Customers
* Products
* Payments
* Reviews
* Sellers

---

## 🧹 Data Cleaning & Preparation

Key steps:

* Removed duplicates
* Removed null and inconsistent values
* Converted timestamps to proper date format
* Merged multiple tables into a unified dataset (`final_data`)

---

## 📈 Key Insights & Business Recommendations

### 🔴 Late Deliveries Impact Customer Satisfaction

**Insight:**
Late deliveries significantly reduce customer satisfaction, with average review scores dropping from **4.15 (on-time)** to **2.55 (late)**.

**Explanation:**
Timely delivery is a core expectation in e-commerce. When delivery promises are not met, it negatively affects customer trust and overall experience.

**Business Recommendation:**

* Improve logistics coordination and last-mile delivery efficiency
* Implement proactive customer communication (e.g., delay notifications)
* Set more realistic delivery estimates to manage expectations

---

### 🔴 Late Deliveries and Customer Retention

**Insight:**
Late deliveries occur more frequently among **one-time customers**, suggesting a link between poor first experiences and lack of repeat purchases.

**Explanation:**
First-time customers are highly sensitive to service quality. A delayed first order may discourage them from returning.

**Business Recommendation:**

* Prioritize delivery reliability for new customers
* Offer incentives (e.g., discounts or vouchers) for delayed first orders
* Improve onboarding experience to build early trust

---

### 🟡 Lower Satisfaction Among One-Time Customers

**Insight:**
One-time customers tend to give slightly lower ratings compared to repeat customers.

**Explanation:**
This may indicate unmet expectations or inconsistent service quality during initial interactions with the platform.

**Business Recommendation:**

* Enhance first-time user experience (UX, communication, support)
* Introduce personalized follow-ups or feedback collection for new users
* Identify and resolve early-stage friction points

---

### 🟢 Improving Delivery Performance Over Time

**Insight:**
Average delivery time shows a slight downward trend, indicating gradual improvement.

**Explanation:**
This suggests the platform is optimizing logistics operations and responding to performance issues.

**Business Recommendation:**

* Continue investing in logistics optimization and supply chain improvements
* Monitor delivery KPIs regularly to sustain performance gains
* Scale successful operational strategies across regions

---

### 🟣 Product Category Performance

**Insight:**
The **health_beauty** category generates the highest revenue, while **bed_bath_table** leads in total orders. The top three most ordered products belong to the top four revenue-generating categories.

**Explanation:**
High-revenue categories likely contain higher-priced items, while high-order categories consist of frequently purchased goods.

**Business Recommendation:**

* Focus marketing efforts on high-revenue categories to maximize profitability
* Optimize inventory for high-demand categories to avoid stockouts
* Bundle or cross-sell products across complementary categories

---

### 🔵 Revenue Growth Trend

**Insight:**
Revenue shows a **strong upward trend** over time, indicating sustained business growth.

**Explanation:**
Growth may be driven by increased customer adoption, improved product offerings, or better platform performance.

**Business Recommendation:**

* Scale operations to support continued growth
* Invest in customer acquisition and retention strategies
* Analyze growth drivers to replicate success in new markets

---

### 🌍 Customer Geographic Distribution

**Insight:**
Customers are primarily concentrated in **São Paulo, Rio de Janeiro, and Minas Gerais**.

**Explanation:**
These regions are major economic and population centers with strong purchasing power and logistics infrastructure.

**Business Recommendation:**

* Strengthen logistics and fulfillment in high-demand regions
* Explore expansion strategies in underserved areas
* Tailor marketing campaigns based on regional demand patterns

---

### 🟠 Late Delivery Rate (7.82%)

**Insight:**
Approximately **7.82% of orders are delivered late**, representing a significant operational gap.

**Explanation:**
While the majority of deliveries are on time, even a small percentage of delays can affect a large number of customers at scale.

**Business Recommendation:**

* Identify root causes of delays (e.g., region, seller, product type)
* Implement performance tracking for sellers and logistics partners
* Set internal benchmarks to reduce late delivery rate over time


---

## 📊 Dashboard Features

* KPI cards (Total Orders, Revenue, Delivery Time, Review Average)
* Revenue trend over time
* Top-selling and most profitable categories
* Late vs On-time delivery comparison
* One-time vs repeat customer comparison
* Customer geographic distribution
---

## 📁 Project Structure

```
brazilian-ecommerce-analytics/
│
├── dashboard/
├── data/
├── scripts/
├── sql/
└── README.md
```


---

## 💡 Future Improvements

* Add predictive modeling (delivery delay prediction)
* Build an interactive web dashboard
* Automate ETL pipeline

---