# Network Intrusion Detection System (NIDS)

An intelligent **Network Intrusion Detection System (NIDS)** that monitors network traffic, analyzes packets, and identifies potentially malicious activity using machine learning.

The system combines network packet capture, traffic feature extraction, machine-learning-based classification, and a Flask dashboard to provide visibility into network activity and detected threats.

## 🚀 Overview

Traditional network monitoring focuses on observing traffic, while an intrusion detection system also analyzes traffic patterns to identify suspicious behavior.

This project aims to automate that process by:

- Capturing and analyzing network packets.
- Processing network traffic into meaningful features.
- Classifying traffic as benign or potentially malicious.
- Supporting analysis of previously captured PCAP files.
- Storing packet analysis results in a MySQL database.
- Displaying detection results through a web dashboard.

## ✨ Key Features

### 📡 Network Traffic Capture
- Capture live network traffic using Scapy.
- Monitor packets from a network interface.
- Extract relevant packet information for further analysis.

### 📂 PCAP File Analysis
- Upload previously captured PCAP files.
- Read and process packets from uploaded captures.
- Analyze traffic using the detection pipeline.

### 🤖 Machine Learning-Based Detection
- Process network traffic into structured features.
- Apply preprocessing techniques before classification.
- Use machine-learning models to distinguish benign and malicious traffic.
- Generate predictions and confidence scores.

### 📊 Monitoring Dashboard
- View analyzed network traffic.
- Monitor total packet records.
- View benign and detected attack traffic.
- Inspect recent packet logs, including source IP, destination IP, protocol, and prediction results.

### 🗄️ Database Integration
- Store analyzed packet information using Flask-SQLAlchemy.
- Use MySQL for persistent storage.
- Retrieve recent detection records for dashboard visualization.

## 🧠 Machine Learning Approach

The project uses a machine-learning pipeline for network traffic classification.

The development process includes:

1. **Data Collection:** Use network intrusion detection datasets, including CICIDS2017.
2. **Data Preprocessing:** Clean traffic records and prepare features for model training.
3. **Feature Engineering:** Extract relevant network traffic attributes.
4. **Feature Scaling:** Apply StandardScaler where required.
5. **Encoding:** Convert categorical attributes into numerical representations.
6. **Model Training:** Experiment with classification algorithms.
7. **Prediction:** Classify network traffic into benign or attack categories.

Models explored during development include:

- Logistic Regression
- Decision Tree
- Random Forest

The objective is to identify suspicious network behavior based on patterns learned from labeled network traffic.

## 🛠️ Technology Stack

| Component | Technologies |
|---|---|
| Backend | Python, Flask |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Packet Capture | Scapy |
| Database | MySQL |
| ORM | Flask-SQLAlchemy |
| Frontend | HTML, CSS, JavaScript |
| Templating | Jinja2 |
| Containerization | Docker |

## 🏗️ System Architecture

```text
                 NETWORK TRAFFIC
                        |
             +----------+----------+
             |                     |
             v                     v
       Live Packet Capture    PCAP File Upload
             |                     |
             v                     v
          Scapy Packet Analysis
                        |
                        v
              Feature Extraction
                        |
                        v
                Preprocessing
                        |
                        v
              ML Classification
                        |
              +---------+---------+
              |                   |
              v                   v
            BENIGN             ATTACK
              |                   |
              +---------+---------+
                        |
                        v
                Database Logging
                        |
                        v
                 Flask Backend
                        |
                        v
                Web Dashboard
```

## 📁 Project Structure

```text
NIDS/
│
├── capture/
│   ├── live_sniffer.py
│   └── pcap_reader.py
│
├── dashboard/
│
├── database/
│   ├── models.py
│   └── ...
│
├── detector/
│
├── features/
│
├── ml/
│
├── prediction/
│
├── reports/
│
├── static/
│
├── templates/
│
├── uploads/
│
├── app.py
├── config.py
├── check_features.py
├── replay_attack.py
├── requirements.txt
├── Dockerfile
└── README.md
```

## ⚙️ Installation & Setup

### Prerequisites

Install the following before running the project:

- Python 3.11 or later
- MySQL Server
- Git
- Network interface access for live packet capture

### 1. Clone the Repository

```bash
git clone https://github.com/Thomas7474/NIDS.git

cd NIDS
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On Linux/macOS:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create a database in MySQL:

```sql
CREATE DATABASE nids;
```

Create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key

DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=nids
```

Replace the values with your own database credentials.

The application uses Flask-SQLAlchemy to connect to the database and initialize the required tables.

### 5. Run the Application

Start the Flask application:

```bash
python app.py
```

Open the local application in your browser:

```text
http://127.0.0.1:5000
```

**Note:** Live packet capture may require administrator/root privileges and appropriate network interface permissions. Run the application only in an authorized testing environment.

## 📡 Application Workflow

1. Start the NIDS application.
2. Capture live network traffic or upload an existing PCAP file.
3. Analyze the captured packets.
4. Extract and preprocess relevant traffic features.
5. Apply the machine-learning detection pipeline.
6. Store prediction results in the database.
7. View packet information and detection statistics through the dashboard.

## 🔐 Security & Responsible Usage

This project is intended for educational purposes, research, and authorized network security monitoring.

- Only capture traffic on networks where you have permission.
- Do not use packet capture to intercept unauthorized communications.
- Keep database credentials and secret keys outside version control.
- Use controlled environments when testing intrusion detection capabilities.

## 🔮 Future Improvements

- Real-time threat alert notifications.
- Improved attack classification and model evaluation.
- More advanced feature selection techniques.
- Enhanced traffic visualization and reporting.
- Detection performance monitoring.
- Support for additional network intrusion datasets.

## 👨‍💻 Author

**Thomas Tharakan**

Computer Science and Engineering

GitHub: [Thomas7474](https://github.com/Thomas7474)

**Repository:** [Network Intrusion Detection System](https://github.com/Thomas7474/NIDS)

---

⭐ If you find this project useful, consider giving the repository a star!
