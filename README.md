# 📰 AI News Event Clustering & Timeline Builder

## 📌 Project Overview

In modern digital media, the same real-world event is reported across multiple news platforms and timelines, making it difficult to understand how events evolve over time.

This project builds an **AI-powered system** that automatically:

* Groups news articles into real-world events
* Constructs chronological timelines for each event
* Generates summaries describing event evolution

The system leverages **Natural Language Processing (NLP)** and **unsupervised machine learning** techniques to transform unstructured news data into meaningful insights.

---

## 🚀 Key Features

✅ Automated news article clustering into events
✅ Chronological timeline construction
✅ Event labeling using keyword extraction
✅ Event summary generation
✅ Interactive Streamlit dashboard
✅ Data preprocessing pipeline

---

## 🧠 Technologies Used

| Category             | Tools                        |
| -------------------- | ---------------------------- |
| Programming Language | Python                       |
| Data Processing      | Pandas, NumPy                |
| NLP                  | TF-IDF / Sentence Embeddings |
| Clustering           | KMeans / Agglomerative       |
| Visualization        | Plotly, Streamlit            |
| Machine Learning     | Scikit-learn                 |

---

## 📂 Project Structure

```
AI_Project/
│
├── NLP.py                        # Streamlit application
├── convert_to_parquet.py         # Data preprocessing
├── your_cleaned_dataset.csv
├── your_cleaned_dataset.parquet
├── Notebook/                     # Experiments
├── README.md
```

---

## 📊 Dataset

Public news dataset containing:

* Article Title
* Description / Content
* Published Date
* Source (optional)

Data cleaning steps:

* Lowercasing text
* Removing special characters
* Handling missing values
* Date formatting

---

## 🔍 Methodology

### 1️⃣ Text Representation

News articles converted into vectors using:

* TF-IDF / Sentence Embeddings

This captures semantic similarity between articles.

---

### 2️⃣ Event Clustering

Unsupervised learning used to group articles into events.

Algorithms explored:

* KMeans
* Agglomerative Clustering

Cluster quality evaluated using:

* Silhouette Score
* Elbow Method

---

### 3️⃣ Event Labeling

Clusters labeled using:

* Frequent keywords
* Representative titles
* Rule-based logic

---

### 4️⃣ Timeline Construction

For each cluster:

* Articles sorted by publication date
* Event progression visualized over time

Interactive timelines created using Plotly.

---

### 5️⃣ Event Summary Generation

Summaries generated using extractive methods by selecting key sentences from articles.

---

## 🖥️ Streamlit Dashboard

The dashboard allows users to:

* Select detected events
* View timelines
* Explore articles inside clusters
* Read event summaries

Run locally:

```bash
streamlit run NLP.py
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/AI_Project.git
cd AI_Project
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

Activate:

Windows:

```
venv\Scripts\activate
```

Mac/Linux:

```
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📈 Sample Outputs

* Event clusters
* Timeline visualizations
* Event summaries
* Article exploration

(Add screenshots here if available)

---

## 🧩 Challenges Faced

* Determining optimal number of clusters
* Handling noisy data
* Generating meaningful event labels
* Processing large datasets efficiently

---

## 💡 Future Improvements

* Real-time news ingestion
* LLM-based summarization
* Event importance ranking
* Country-wise filtering

---

## 📚 Learning Outcomes

* NLP pipelines for real-world data
* Unsupervised clustering techniques
* Data storytelling & visualization
* End-to-end AI system design

---

## 👨‍💻 Author

**K. Guru Vishnu**
B.Tech — Computer Science (Artificial Intelligence)

GitHub: https://github.com/guruvish

---

## ⭐ If You Like This Project

Please give a star ⭐ on GitHub!

![sample image](image.png)
