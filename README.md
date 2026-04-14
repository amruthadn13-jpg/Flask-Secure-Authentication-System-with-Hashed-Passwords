# 🔐 Flask Secure Authentication System (SQLite + Hashed Passwords)

## 📌 Overview

This project is a **secure Authentication System** built using **Flask (Python)**, **SQLite**, and **HTML/CSS**, with:

* ✅ Password Hashing
* ✅ Session-based Authentication
* ✅ Protected Routes

It simulates how real-world applications securely handle user credentials and login systems.

---

## ⚙️ Features

✔️ User Registration system
✔️ Secure password storage (hashed passwords)
✔️ User Login system
✔️ Session-based authentication
✔️ Protected dashboard page
✔️ Logout functionality
✔️ SQLite database integration
✔️ Clean UI (Login + Register)

---

## 🛠️ Tech Stack

* **Backend:** Python (Flask)
* **Frontend:** HTML, CSS
* **Database:** SQLite3
* **Security:** Werkzeug (Password Hashing)
* **Authentication:** Flask Sessions

---

## 📂 Project Structure

```id="proj3"
flask-secure-authentication-system/
│
├── app.py                 # Main Flask application
├── users.db              # SQLite database (auto-created)
│
├── templates/
│   ├── index.html        # Login + Register page
│   └── dashboard.html    # Protected dashboard
│
└── README.md             # Documentation
```

---

## 🔄 How It Works

### 🔹 Registration Flow

1. User enters username & password
2. Backend checks if user already exists
3. Password is **hashed securely**
4. User is stored in database

---

### 🔹 Login Flow

1. User enters credentials
2. Backend retrieves hashed password
3. Password is verified using hash comparison
4. If valid:

   * Session is created
   * Redirect to dashboard

---

### 🔹 Dashboard Access

* Only accessible if user is logged in
* Protected using session check

---

### 🔹 Logout Flow

* Session is cleared
* User is redirected to home page

---

## 🔐 Security Implementation

### ✅ Password Hashing

```python id="code1"
generate_password_hash(password)
```

* Converts password into a secure hash
* Prevents storing plain text passwords

---

### ✅ Password Verification

```python id="code2"
check_password_hash(stored_password, password)
```

* Compares input password with stored hash

---

### ✅ Session Management

```python id="code3"
session["user"] = username
```

* Maintains login state

---

## 🧠 Backend Concepts Used

* Flask routing
* Form handling (`request`)
* SQLite database operations
* Password hashing (Werkzeug)
* Session management
* Route protection
* Redirect handling

---

## 🌐 Frontend

* **index.html**

  * Login form
  * Registration form
  * Displays messages

* **dashboard.html**

  * Displays logged-in user
  * Logout button

---

## ▶️ How to Run

### 1️⃣ Install Dependencies

```bash id="run1"
pip install flask
```

*(Werkzeug comes with Flask by default)*

---

### 2️⃣ Run the Application

```bash id="run2"
python app.py
```

---

### 3️⃣ Open in Browser

```id="run3"
http://127.0.0.1:5000/
```

---

## 📸 Sample Output

* ✅ `Registered Successfully`
* ❌ `Username already exists`
* ❌ `Wrong Password`
* ❌ `User Not Found`
* 🎉 `Welcome user` (Dashboard)

---

## 🔐 Why This Project is Important

This project demonstrates **real-world backend security practices**:

✔️ No plain text passwords
✔️ Secure authentication flow
✔️ Session-based access control

These are **essential skills for backend developer roles**.

---

## 🚀 Future Enhancements

* 🔒 Use environment variables for secret key
* 🍪 Secure session cookies
* 🔑 JWT-based authentication
* 📧 Email verification
* 🔄 Password reset system
* 🎨 Improve UI with Bootstrap

---

## 🧠 Learning Outcomes

* Secure password handling
* Authentication system design
* Session management
* Database integration
* Backend + frontend interaction

---

## 👩‍💻 Author

**Amrutha D N**

---

⭐ If you like this project, consider giving it a star!
