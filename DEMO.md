# 🚀 Live Deployment & Visual Walkthrough (`DEMO.md`)

🔗 **Try the Live App:** [https://streamlit.app](https://streamlit.app)

This visual guide walks through deploying the **Natural Language to SQL & Data Analyst Assistant** to Streamlit Community Cloud and running real-time database queries with automated visualizations.

---

## Step 1: Open Streamlit Community Cloud Workspace
Sign in with GitHub (`dinesh-916`) and click **Create app** to start a new cloud deployment.

<img width="955" height="479" alt="Screenshot 2026-11-27 224239" src="https://github.com/user-attachments/assets/0cbaead3-4024-4c11-911e-b7098e7965df" />


---

## Step 2: Select Public GitHub Repository Deployment
Choose **Deploy a public app from GitHub** to connect the `nl-to-sql-analyst` repository for automated builds.

<img width="959" height="473" alt="Screenshot 2026-11-27 224303" src="https://github.com/user-attachments/assets/32a48610-17d9-48cf-91ed-d3cb16760430" />


---

## Step 3: Configure Repository, Main File & API Secrets
Select `Dinesh-916/nl-to-sql-analyst` (`main` branch), set the main file path to `frontend/streamlit_app.py`, add your `GOOGLE_API_KEY` inside **Advanced settings**, and click **Deploy**.

<img width="959" height="509" alt="Screenshot 2026-11-27 225812" src="https://github.com/user-attachments/assets/b23300bf-6314-4409-9a1a-eead19511f3b" />

<img width="1908" height="1590" alt="screencapture-share-streamlit-io-deploy-2026-11-28-00_31_35" src="https://github.com/user-attachments/assets/8c2a7f19-3a57-4e2d-a882-bc216655765a" />

---

## Step 4: Live Natural Language to SQL & Visual Analytics
1. Inspect the live relational database schema (`customers`, `products`, `orders`) in the left sidebar.
2. Enter a plain-English business question (*"What is the total revenue by product category?"*) and click **Run SQL Analysis**.
3. View the executive business insights, generated SQL query, Pandas DataFrame results, and automatic bar chart breakdown.
<img width="1908" height="2231" alt="screencapture-nl-to-sql-analyst-gxtwbsbqegnhxvsc9c6ypq-streamlit-app-2026-11-28-00_35_30" src="https://github.com/user-attachments/assets/53cf4425-26d6-4591-857f-c21c2e0cc033" />

