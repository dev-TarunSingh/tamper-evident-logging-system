# 🔐 Tamper-Evident Logging System

A secure logging system that ensures log integrity using cryptographic hash chaining.  
This project detects any unauthorized modification, deletion, or reordering of log entries.

---

## 🚀 Overview

Logs are critical in cybersecurity for auditing and forensic analysis. However, attackers often attempt to modify or delete logs to hide malicious activity.

This project implements a **tamper-evident logging mechanism** where each log entry is cryptographically linked to the previous one, ensuring that any alteration is immediately detectable.

---

## 🧠 Key Features

- 🔗 Hash chaining (blockchain-like structure)
- 🛡️ Detects log modification
- 🔄 Detects log reordering
- ❌ Detects log deletion (within chain)
- 👀 Real-time log monitoring
- ⚡ Lightweight and easy to run

---

## 🏗️ System Architecture

System Logs → Monitoring Module → Secure Storage → Verification Module

---

## 🔐 How It Works

Each log entry contains:
- Log message
- Previous hash (prev_hash)
- Current hash (hash)

hash = SHA256(log + prev_hash)

This creates a chain where:
- Any modification breaks the hash
- Any deletion breaks the linkage
- Any reordering invalidates the chain

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/your-username/tamper-evident-logs.git
cd tamper-evident-logs
python3 Task1.py
```

---

## 🧪 Usage

### Monitor Logs (Real-time)

```bash
echo "Login attempted" >> system.log
echo "Wireshark opened" >> system.log
```

---

### Verify Integrity

Select option:
2. Verify Logs

---

### Tampering Detection

Modify secure_logs.json and verify:

❌ Tampering detected

---

## 🧪 Test Cases Covered

- Log modification ✅
- Log reordering ✅
- Log deletion (middle) ✅
- Last log deletion ❌
- Full file rewrite ❌

---

## ⚠️ Limitations

- Does not detect deletion of the last log entry
- Local storage only
- No encryption (only integrity)

---

## 🚀 Future Improvements

- Digital signatures
- Remote log storage
- GUI dashboard
- Real-time alert system
- Integration with system logs

---

## 🛠️ Technologies Used

- Python 3
- hashlib (SHA-256)
- JSON

---

## 👨‍💻 Author

Tarun Singh Chauhan
