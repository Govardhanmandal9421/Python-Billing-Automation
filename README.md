# 🍴 Restaurant Automation & Production POS Billing System

[![Python 3.x](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![CLI Automation](https://img.shields.io/badge/CLI-Automation-orange?style=for-the-badge)](https://github.com/Govardhanmandal9421/Python-Billing-Automation)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Govardhan_Mandal-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/govardhan-mandal-268121440/)

A modular, terminal-based Point-of-Sale (POS) and order billing automation system engineered in Python. Designed for commercial food businesses to streamline table ordering, dynamic item cataloging, real-time price accumulation, and tax-compliant invoice generation.

---

## ✨ Key Capabilities

* 📋 **Dynamic Digital Menu:** Structured dictionary-driven catalog containing food items, categorized pricing, and inventory codes.
* ⚡ **Real-Time Order Accumulator:** Interactive loop processing multiple menu selections, custom quantities, and instant subtotal arithmetic.
* 🛡️ **Robust Input Validation:** Exception handling preventing invalid item inputs, negative quantities, or unexpected terminations.
* 🧾 **Structured Invoice Formatter:** Clean ASCII receipts displaying itemized breakdown, unit prices, quantities, subtotal, and grand total.
* 🔄 **Extensible OOP Architecture:** Modular codebase easily extensible with SQLite/PostgreSQL storage or web API endpoints.

---

## 🛠️ Architecture & Core Logic

```text
┌───────────────────────────────────────┐
│           Start Program               │
└──────────────────┬────────────────────┘
                   ▼
┌───────────────────────────────────────┐
│       Display Formatted Menu          │
└──────────────────┬────────────────────┘
                   ▼
┌───────────────────────────────────────┐
│     Prompt Item Selection & Qty       │◄────────┐
└──────────────────┬────────────────────┘         │
                   ▼                              │
┌───────────────────────────────────────┐         │
│     Validate Item & Calculate Price   │         │ (Order Another Item?)
└──────────────────┬────────────────────┘         │
                   ▼                              │
┌───────────────────────────────────────┐         │
│      Append to Active Order List      ├─────────┘
└──────────────────┬────────────────────┘
                   ▼ (User Finalizes)
┌───────────────────────────────────────┐
│     Generate Formatted Final Bill     │
└───────────────────────────────────────┘
```

---

## 📊 Sample Execution & Invoice Simulation

```text
=====================================================
            GOVARDHAN'S RESTAURANT POS               
=====================================================
Item Code   Item Description                 Price (INR)
-----------------------------------------------------
101         Classic Cheeseburger             ₹ 120
102         Crispy French Fries              ₹  50
103         Chilled Beverage (Coke)          ₹  40
104         Margherita Pizza                 ₹ 200
105         Chocolate Ice Cream              ₹  80
=====================================================

Selected: French Fries (Qty: 3)  --> Subtotal: ₹ 150
Selected: Margherita Pizza (Qty: 5) --> Subtotal: ₹ 1000

-----------------------------------------------------
TAX INVOICE SUMMARY:
-----------------------------------------------------
• 3x Crispy French Fries             @ ₹ 50 = ₹  150
• 5x Margherita Pizza                @ ₹200 = ₹ 1000
-----------------------------------------------------
GRAND TOTAL:                         ₹ 1,150
=====================================================
           Thank you for your visit!
```

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Govardhanmandal9421/Python-Billing-Automation.git
   cd Python-Billing-Automation
   ```

2. **Navigate to the source directory & run:**
   ```bash
   cd "Restaurant Billing Automation System"
   python main.py
   ```

---

## 👨‍💻 Author & Connect

* **Developer:** Govardhan Mandal
* **Portfolio:** [govardhanmandal9421.github.io](https://govardhanmandal9421.github.io)
* **LinkedIn:** [linkedin.com/in/govardhan-mandal-268121440](https://www.linkedin.com/in/govardhan-mandal-268121440/)
* **GitHub:** [github.com/Govardhanmandal9421](https://github.com/Govardhanmandal9421)
* **Email:** [g.s.mandal433@gmail.com](mailto:g.s.mandal433@gmail.com)
