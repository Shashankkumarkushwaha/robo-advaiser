# 💰 AI-Driven Behavior-Based Financial Robo-Advisor

## 📌 Overview

The **AI-Driven Behavior-Based Financial Robo-Advisor** is a web-based application that helps users analyze their financial behavior and provides risk-based insights. It evaluates user inputs such as income, expenses, and savings to classify financial risk levels and display results through an interactive dashboard with graphs.

---

## 🚀 Features

* 🔐 User Registration & Login System
* 📊 Financial Data Analysis (Income, Expense, Savings)
* 🤖 Risk Classification (Low, Medium, High)
* 📈 Interactive Graphs using Chart.js
* 💾 Data Storage using SQLite
* 📁 User History Tracking
* 🎨 Attractive Dashboard UI

---

## 🛠️ Tech Stack

* **Frontend:** HTML, CSS
* **Backend:** Python (Flask)
* **Database:** SQLite
* **Visualization:** Chart.js
* **Development Tool:** VS Code

---

## 📂 Project Structure

```
AI-Robo-Advisor/
│
├── server.py              # Flask backend
├── model.py               # Risk calculation logic
├── database.db            # SQLite database (auto-generated)
├── requirements.txt       # Python dependencies
│
├── templates/
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
│
├── static/
│   ├── style.css
│   └── chart.js (optional)
│
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/AI-Robo-Advisor.git
cd AI-Robo-Advisor
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Run the Server

```
python server.py
```

---

### 4️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

## 🧠 How It Works

1. User registers or logs in
2. Enters financial data (income, expense, savings)
3. Backend processes data using risk calculation logic
4. Data is stored in SQLite database
5. Dashboard displays results and graphs

---

## 🤖 Risk Calculation Logic

```
ratio = savings / (income + 1)

if ratio < 0.2:
    High Risk
elif ratio < 0.5:
    Medium Risk
else:
    Low Risk
```

---

## 📊 Output

* Risk Level (Low / Medium / High)
* Financial Data Graphs
* User History Table

---

## ⚠️ Limitations

* Uses basic rule-based logic
* No real-time financial data
* Basic security features

---

## 🔮 Future Enhancements

* Machine Learning integration
* Real-time stock market API
* Mobile application
* Advanced dashboard analytics
* Secure password encryption

---

## 🎓 Learning Outcomes

* Flask Web Development
* Database Integration
* Data Visualization
* AI-based Decision Making

---

## 👨‍💻 Author

**Your Name**

---

## 📌 Note

This project is developed for educational purposes and demonstrates the integration of web technologies with AI-based financial analysis.

---
