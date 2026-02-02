

# Machine Learning Pipeline Project

This project refactors an existing Jupyter notebook for heart disease predict (Yes/No) into a **simple, structured machine learning pipeline** that follows real-world ML system practices.

The pipeline is modular, reusable, and closer to production-style workflows.

---

## 📌 Project Overview

The pipeline consists of the following stages:

1. **Preprocessing & Feature Engineering**
2. **Model Training**
3. **Model Evaluation**
4. **Model Deployment (API)**

Key enhancements include:

* Feature engineering support
* Training multiple models
* Automatic selection of the best model using **F1-score**
* A lightweight **model registry**
* A rule-based system that replaces an existing model **only if the new model performs better**

---

## 🧠 Model Selection Logic

* Multiple models are trained during the pipeline run.
* Each model is evaluated using  **F1-score** .
* The model with the highest F1-score is selected.
* A new model replaces the existing registered model  **only if** :
  <pre class="overflow-visible! px-0!" data-start="1066" data-end="1110"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>new_f1_score</span><span> > existing_f1_score
  </span></span></code></div></div></pre>

This ensures performance never degrades when updating models.

---

## 📁 Model Registry

* Implemented using a **simple JSON file**
* Stores:
  * Model metadata
  * Model path
  * F1-score
* Designed for local experimentation and learning purposes

---

## 🚀 How to Run the Project

### 1️⃣ Install Dependencies

<pre class="overflow-visible! px-0!" data-start="1426" data-end="1469"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install -r requirements.txt
</span></span></code></div></div></pre>

### 2️⃣ Run the ML Pipeline

<pre class="overflow-visible! px-0!" data-start="1499" data-end="1529"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python pipeline.py
</span></span></code></div></div></pre>

This will:

* Perform preprocessing and feature engineering
* Train multiple models
* Evaluate them using F1-score
* Update the model registry if a better model is found

---

### 3️⃣ Start the API

<pre class="overflow-visible! px-0!" data-start="1728" data-end="1755"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>uvicorn app:app
</span></span></code></div></div></pre>

Once running, the API can be used to serve predictions using the  **currently registered best model** .

# Machine Learning Pipeline Project

This project refactors an existing Jupyter notebook into a **simple, structured machine learning pipeline** that follows real-world ML system practices.

The pipeline is modular, reusable, and closer to production-style workflows.

---

## 📌 Project Overview

The pipeline consists of the following stages:

1. **Preprocessing & Feature Engineering**
2. **Model Training**
3. **Model Evaluation**
4. **Model Deployment (API)**

Key enhancements include:

* Feature engineering support
* Training multiple models
* Automatic selection of the best model using **F1-score**
* A lightweight **model registry**
* A rule-based system that replaces an existing model **only if the new model performs better**

---

## 🧠 Model Selection Logic

* Multiple models are trained during the pipeline run.
* Each model is evaluated using  **F1-score** .
* The model with the highest F1-score is selected.
* A new model replaces the existing registered model  **only if** :
  <pre class="overflow-visible! px-0!" data-start="1066" data-end="1110"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre!"><span><span>new_f1_score</span><span> > existing_f1_score
  </span></span></code></div></div></pre>

This ensures performance never degrades when updating models.

---

## 📁 Model Registry

* Implemented using a **simple JSON file**
* Stores:
  * Model metadata
  * Model path
  * F1-score
* Designed for local experimentation and learning purposes

---

## 🚀 How to Run the Project

### 1️⃣ Install Dependencies

<pre class="overflow-visible! px-0!" data-start="1426" data-end="1469"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>pip install -r requirements.txt
</span></span></code></div></div></pre>

### 2️⃣ Run the ML Pipeline

<pre class="overflow-visible! px-0!" data-start="1499" data-end="1529"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>python pipeline.py
</span></span></code></div></div></pre>

This will:

* Perform preprocessing and feature engineering
* Train multiple models
* Evaluate them using F1-score
* Update the model registry if a better model is found

---

### 3️⃣ Start the API

<pre class="overflow-visible! px-0!" data-start="1728" data-end="1755"><div class="contain-inline-size rounded-2xl corner-superellipse/1.1 relative bg-token-sidebar-surface-primary"><div class="sticky top-[calc(var(--sticky-padding-top)+9*var(--spacing))]"><div class="absolute end-0 bottom-0 flex h-9 items-center pe-2"><div class="bg-token-bg-elevated-secondary text-token-text-secondary flex items-center gap-4 rounded-sm px-2 font-sans text-xs"></div></div></div><div class="overflow-y-auto p-4" dir="ltr"><code class="whitespace-pre! language-bash"><span><span>uvicorn app:app
</span></span></code></div></div></pre>

Once running, the API can be used to serve predictions using the  **currently registered best model** .


Assumptions:

The system runs locally and uses simple Json file as model registry . only one metric as f1 score is used to compare model 



### Reflection

The coding assistant helped me work faster by suggesting a clear pipeline structure and reusable code patterns. It was especially useful for feature engineering ideas and setting up multi-model training and evaluation. Some suggestions needed small changes to match my dataset and project structure. Occasionally, it proposed more complex tools than necessary. Overall, it saved time but still required my own verification and understanding.
