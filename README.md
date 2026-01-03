# QA Automation & Validation Framework

A Python-based QA automation framework designed to validate software modules through a combination of **manual testing, automated API testing, backend SQL validation, defect analysis, regression testing, and CI integration**.

This project demonstrates real-world QA engineering practices aligned with SDLC, STLC, and Agile workflows.

---

## 🚀 Project Overview

The framework validates a sample software system (REST API + database) by:
- Executing automated API tests using Pytest
- Performing backend data validation using SQL
- Identifying defects via negative testing
- Documenting Root Cause Analysis (RCA)
- Verifying fixes through regression testing
- Automating test execution using Jenkins CI

---

## 🧪 Key Features

- **Hybrid QA Strategy**
  - Manual test case design (positive, negative, edge cases)
  - Automated test execution using Python & Pytest

- **API Automation**
  - Functional validation of REST endpoints
  - Negative and edge-case testing
  - Reusable API client utilities

- **Backend SQL Validation**
  - Direct database validation using SQLite
  - Data integrity checks for users and orders
  - Verification beyond API responses

- **Defect Discovery & RCA**
  - Intentional negative test to expose a business logic defect
  - Root Cause Analysis documented in `RCA.md`
  - Fix verification via regression testing

- **Regression Suite**
  - Full test suite execution after defect fixes
  - Ensures no impact on existing functionality

- **CI/CD Integration**
  - Jenkins pipeline to automate test execution on every build
  - Fails the build if any test fails

---

## 🛠️ Tech Stack

- **Language:** Python  
- **Frameworks & Tools:** Pytest, Flask  
- **Database:** SQLite  
- **Automation:** Requests  
- **CI/CD:** Jenkins  
- **Version Control:** Git, GitHub  

---

## 📁 Project Structure

qa-automation-framework/
│
├── app/ # System Under Test (Flask API)
│ └── app.py
│
├── tests/
│ ├── automation/ # Automated API & SQL tests
│ ├── regression/ # Regression test runner
│
├── utils/ # API & DB utilities
│
├── ci/
│ └── jenkinsfile # Jenkins CI pipeline
│
├── RCA.md # Root Cause Analysis documentation
├── requirements.txt
└── README.md


---

## ▶️ How to Run the Project

### 1️⃣ Install Dependencies
```bash
python -m pip install -r requirements.txt
```
### 2️⃣ Start the Application
python app/app.py

### 3️⃣ Run Automated Tests
python -m pytest

All tests must pass for a successful validation cycle.

### 🔍 Sample Defect Covered

Issue: Order API accepted invalid quantity values (≤ 0)
Detection: Negative automated test
Resolution: Input validation added
Verification: Full regression suite executed successfully

Detailed analysis is available in RCA.md.

### 🔄 CI/CD Workflow

Jenkins pipeline installs dependencies

Executes full Pytest automation suite

Build fails automatically if any test fails

Ensures early defect detection and stable releases

### 🎯 Learning Outcomes

Practical experience in QA automation

Backend validation using SQL

Defect analysis and RCA documentation

Test isolation and regression handling

CI/CD integration for automated quality checks

### 📌 Note

This project is intended to demonstrate QA engineering practices and is not a production deployment.
