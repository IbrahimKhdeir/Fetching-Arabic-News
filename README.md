<<<<<<< HEAD
# 📰 Arabic News Fetching & Editing System — n8n + Streamlit  
**Author:** Ibrahim Khdier  
**Project:** Fetch Arabic News

A complete automated system for **fetching**, **filtering**, and **editing** Arabic news using:  
- **n8n** (backend automation & LLM orchestration)  
- **Streamlit** (frontend UI)  
- **LLM – OpenRouter Model** 
This project focuses ONLY on **Arabic news ingestion**, selection, and editorial transformation.

---

## 🌐 System Overview

When the user clicks **“جلب الأخبار العربية” (Fetch Arabic News)** in Streamlit:

1. Streamlit sends a request → `/webhook-test/arabic-news`  
2. n8n automatically fetches RSS feeds from several Palestinian and Arab news sources  
   (WAFA – Shehab – Al-Quds – Al Jazeera – Palestine TV – Ma’an …)  
3. n8n filters the results to show **only news related to Palestine**, such as:  
   - الاحتلال الإسرائيلي (Israeli occupation)  
   - غزة  
   - القدس  
   - المقاومة الفلسطينية  
   - الشهداء / الأسرى  
   - أي أخبار عاجلة وهامة  

4. n8n returns ONLY **5 filtered news items**  
5. Streamlit displays them in a clean, modern card layout  
6. User selects any item and chooses an **editorial policy**  
7. Streamlit sends the selected article → `/webhook-test/edit-text`  
8. n8n rewrites the article using **LLM – OpenRouter Model** according to the chosen policy  
9. Streamlit shows the final polished editorial version  

---

## 🎯 Features

### 📰 **Arabic News Module (Main Focus of This Project)**
✔ Fetch news from multiple official Arabic RSS feeds  
✔ Keyword-based filtering for Palestine-related topics  
✔ Limit results to **5 items only**  
✔ Clean, responsive UI with card-style display  
✔ User can select any news item  
✔ Instant editing via editorial policies using LLM  
=======
# 📰 Arabic News Aggregator (n8n + Streamlit)

A complete automated workflow that collects and cleans **Arabic news from multiple Palestinian sources**, merges them, and displays them inside a **Streamlit-based editorial dashboard**.

---

## 🚀 Project Overview

This project connects a **Streamlit app** with an **n8n workflow** via a public **Webhook**.
When the user clicks the button **"🔄 جلب الأخبار من المصادر العربية"**, the Streamlit frontend sends a request to the n8n webhook.
The workflow then fetches, filters, and formats the latest Arabic news articles from trusted sources before returning them as structured JSON data.

---

## ⚙️ n8n Workflow Structure

Below is the logical flow (as shown in the image):
<img width="1276" height="363" alt="image" src="https://github.com/user-attachments/assets/781a1e7b-b7c5-47b8-b6ea-20e3422fa1b7" />

<img width="1106" height="445" alt="image" src="https://github.com/user-attachments/assets/c150d347-4839-43ae-b7ee-061b7361b91d" />


1. **Webhook (Trigger)**
   Receives requests from the Streamlit app with an optional `limit` parameter.

## 🧠 Editorial Policies

| Policy Name | Description |
|-------------|-------------|
| **Najah Media** | Neutral, academic, analytical tone |
| **Gaza TV** | Emotional, national, human-centered tone (mandatory terms: الاحتلال – الشهداء – الأسرى…) |
| **Najah News** | Direct journalistic writing, chronological order |

These prompts are built inside **n8n Set Nodes** and processed by Google Gemini.

---

## 🏗 System Architecture

Streamlit UI → Arabic News Button → n8n Arabic RSS Workflow → Filter + Limit to 5 → JSON → User Selection → edit-text Webhook →LLM – OpenRouter Model → Final Edited Article

---

## 🧩 n8n Workflows (Backend)

### 1️⃣ `arabic-news` Workflow
- Fetches RSS feeds (WAFA, Shehab, Al-Quds, Al Jazeera, etc.)
- Cleans XML → extracts `<item>` nodes
- Filters news using keywords:
  - فلسطين، غزة، الاحتلال، القدس، المقاومة، الشهيد، الأسرى، عاجل…
- Limits output to **5 items**
- Returns structured JSON to Streamlit:

```json
{
  "title": "...",
  "description": "...",
  "pubDate": "...",
  "link": "..."
}
```

### 2️⃣ `edit-text` Workflow
- Receives `policy` + `text`
- Routes through a Switch Node based on:
  - `Gaza TV`
  - `Najah Media`
  - `Najah News`
- Builds the editorial prompt in Arabic
- Uses *LLM – OpenRouter Model** model
- Returns a fully edited article with sections like:
  - التصنيف  
  - العنوان  
  - المقدمة  
  - التفاصيل  
  - الخاتمة  
  - الكلمات المفتاحية  

---

## 🎨 Streamlit Frontend

The UI includes:

- Dark gradient background  
- Arabic-right aligned layout  
- Animated cards for each news item  
- Selection highlighting for the chosen news  
- Buttons for editorial policies  
- Live output display in a styled card  

### Main UI Flow

1. User clicks **“🌐 جلب الأخبار العربية”**  
2. The app displays exactly **5 news cards**  
3. User clicks **“اختيار هذا الخبر”** on one card  
4. The selected card is highlighted  
5. The full content is shown in a separate block  
6. User chooses one of the editorial buttons:
   - 📚 Najah Media  
   - 📺 Gaza TV  
   - 📰 Najah News  
7. The app sends the formatted article to `/webhook-test/edit-text`  
8. The edited result is shown under **“النص بعد تطبيق السياسة التحريرية”**  

---

## 📂 Project Structure

```bash
📦 project/
 ┣ 📜 editor_app.py           # Streamlit frontend
 ┣ 📜 README.md               # Documentation (this file)
 ┣ 📂 workflows/              # n8n exported JSON workflows
 ┗ 📂 assets/                 # Optional images or config
```

---

## ⚙️ Installation & Setup

### 1️⃣ Python Environment

```bash
pip install streamlit requests
```

### 2️⃣ n8n

Run n8n locally:
=======
2. **Extract Parameters**
   Reads query parameters such as `limit` and passes them to the HTTP requests.

3. **HTTP Requests**

   * `HTTP Request - Maan News` → Fetches XML feed from [maannews.net](https://maannews.net)
   * `HTTP Request - Shehab News` → Fetches XML feed from [shehabnews.com](https://shehabnews.com)
   * `HTTP Request - Al-Quds` → Fetches XML feed from [alquds.com](https://alquds.com)

4. **Clean XML & XML Parser**
   Each source is cleaned and parsed into JSON format.

5. **Extract & Merge Items**
   Combines all parsed articles from the three sources into one unified array.

6. **Filter Palestine News**
   Keeps only relevant news items based on Arabic keywords (like "فلسطين", "القدس", etc).

7. **Clean & Format**
   Normalizes fields such as `title`, `description`, `link`, `pubDate`, and `source`.

8. **Format Response**
   Structures the final JSON output as:

   ```json
   {
     "status": "success",
     "count": 15,
     "data": [...],
     "sources": ["Maan News", "Shehab News", "Al-Quds"],
     "timestamp": "2025-11-06T12:00:00Z"
   }
   ```

9. **Respond to Webhook**
   Sends the formatted data back to the Streamlit frontend.

---

## 💻 Streamlit Frontend

* Displays a clean dashboard with fetched Arabic news articles.
* Shows the count of fetched items and their sources.
* Handles cases where no articles are found.
* Provides live refreshing through the **Fetch Arabic News** button.

---
## 🎥 Project Demo Video

You can watch a full walkthrough of how the **Fetching Arabic News** works —  
including **n8n workflow setup**, **Streamlit interface**, and **live text processing demo** —  
in the following video:

🔗 **Watch here:** [Project Demo Video](https://drive.google.com/file/d/1QcHyz3OVgzOMeCAIBZFlIwOC0sJjh3iK/view?usp=sharing)

---


## 🔗 Example Webhook URL

```
http://localhost:5678/webhook/fetch-arabic-news?limit=10
```

The Streamlit app sends requests to this endpoint and receives structured JSON in return.

---

## 🧱 Tech Stack

| Component          | Technology                      |
| ------------------ | ------------------------------- |
| Backend Automation | n8n                             |
| Frontend UI        | Streamlit                       |
| Data Format        | JSON                            |
| Sources            | Maan News, Shehab News, Al-Quds |

---

## 🧪 Example Output

```json
{
  "status": "success",
  "count": 5,
  "data": [
    {
      "title": "الاحتلال يقتحم مدينة نابلس",
      "description": "قوات الاحتلال اقتحمت البلدة القديمة...",
      "source": "Maan News",
      "publishedAgo": "قبل ساعتين"
    }
  ],
  "sources": ["Maan News", "Shehab News", "Al-Quds"]
}
```

---

## 🧰 Setup Instructions

### 1️⃣ Run n8n

```bash
n8n start
```

### 2️⃣ Run Streamlit App
<img width="1888" height="869" alt="image" src="https://github.com/user-attachments/assets/53330d78-da53-4efb-9252-6533cfdb8f95" />


```bash
n8n start
```

<<<<<<< HEAD
Make sure these endpoints are available:

- `/webhook-test/arabic-news`
- `/webhook-test/edit-text`

(They should match the URLs configured in `editor_app.py`.)

---

## ▶️ Running the Application

Start the Streamlit app:

```bash
streamlit run editor_app.py
```

Then open in the browser:

```text
http://localhost:8501
```

You can now:

- Fetch Arabic news from Palestinian/Arab sources  
- Select any of the 5 filtered items  
- Apply the editorial policy you want  
- Copy and publish the final edited text  

---

## 👤 Author

**Developed by:** *Ibrahim Khdier*  

A focused Arabic news automation pipeline that combines **RSS**, **n8n**, **LLM – OpenRouter Model**, and **Streamlit** into one editorial tool.
=======
### 3️⃣ Fetch News

Click the **🔄 Fetch Arabic News** button in the Streamlit interface to trigger the webhook.

---

## 🏁 Status

✅ Workflow fully operational — fetches, cleans, merges, and returns Arabic news seamlessly.

---

## 🧑‍💻 Author
<img width="621" height="617" alt="image" src="https://github.com/user-attachments/assets/cd937331-c07a-4cf3-8709-3b60aed8ebc4" />

Developed by **[ibrahim khdair]**
Streamlit × n8n Automation Project — 2025
=======
# Fetching-Arabic-News
>>>>>>> 2984bc0d14dd46da0be991f5dbc950ccb597d8ea
