# 📧 AI Cold Mail Generator
A powerful end-to-end tool designed to help job seekers automate personalized cold emails. This app scrapes job descriptions from career pages (even those with anti-bot protections) and uses an LLM to map a candidate's specific skills and portfolio to the role.

---

## 🚀 Features
* **Multi-Level Web Scraping:** Uses a fallback logic (WebBaseLoader → Selenium Headless → Selenium Headed) to bypass anti-bot systems like Akamai and Cloudflare.
* **Skill-to-Job Mapping:** Leverages **ChromaDB** as a vector store to retrieve the most relevant portfolio links based on the job requirements.
* **LLM Integration:** Utilizes LangChain and **Groq (Llama 3)** to generate high-conversion, professional cold emails.
* **User-Friendly UI:** Built with **Streamlit** for a seamless user experience.

---

## 📸 Demo
![Project Screenshot](Output.png)
*(Replace the path above with your actual image filename)*

---

## 🛠️ Tech Stack
* **Language:** Python
* **Frameworks:** LangChain, Streamlit
* **Scraping:** Selenium, BeautifulSoup
* **Database:** ChromaDB (Vector Store)
* **AI Model:** Llama 3 (via Groq API)

---

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/FahadKhan2004/coldemail.git](https://github.com/FahadKhan2004/coldemail.git)
   cd coldemail

2. **Install Dependencies:**
    ```bash
    pip install -r requirements.txt

3. **Set up Environment variables in .env**

4. **RUn the Application:**
    ```bash
    streamlit run app/main.py