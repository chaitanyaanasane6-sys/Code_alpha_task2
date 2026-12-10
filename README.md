# 🤖 AI-Powered FAQ Chatbot

An intelligent and interactive FAQ Chatbot developed as part of the **CodeAlpha Artificial Intelligence Internship – Task 2**.

This project helps users get instant answers to frequently asked questions through a conversational interface. It uses Natural Language Processing (NLP) and intelligent FAQ matching to understand user queries and provide relevant responses.

## ✨ Features

- 💬 Interactive chatbot interface.
- 🧠 NLP-based question matching.
- ⚡ Instant responses to user queries.
- 🔍 Intelligent FAQ search and matching.
- 💡 Quick reply suggestions.
- ⌨️ Typing indicator for a realistic chat experience.
- 📱 Responsive design for desktop and mobile.
- 🤝 Automatic fallback responses when an answer is unavailable.
- 📚 Customizable FAQ database.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Backend API |
| NLP | Question understanding and matching |
| JavaScript | Frontend functionality |
| React.js / Next.js | User interface |
| Tailwind CSS | UI styling |
| JSON | FAQ data storage |
| HTML & CSS | Web interface |

## 📂 Project Structure

```text
Code_alpha_task2/
│
├── app.py
├── faq_matcher.py
├── nlp_utils.py
├── faqs.json
├── test_backend.py
│
├── ChatApp.js
├── ChatInput.js
├── MessageBubble.js
├── Header.js
├── QuickReplies.js
├── TypingIndicator.js
│
├── api.js
├── page.js
├── layout.js
├── globals.css
│
├── demo.html
├── requirements.txt
├── package.json
├── env.local.example
│
├── demo-desktop-initial.jpg
├── demo-desktop-answer.jpg
├── demo-mobile-answer.jpg
│
└── README.md
```

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/chaitanyaanasane6-sys/Code_alpha_task2.git
```

### 2. Open Project Folder

```bash
cd Code_alpha_task2
```

### 3. Set Up Python Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the Backend

```bash
python app.py
```

### 6. Install Frontend Dependencies

Open another terminal:

```bash
npm install
```

### 7. Start the Frontend

```bash
npm run dev
```

Open your browser and visit:

```text
http://localhost:3000
```

*Note: Configure the backend API URL and environment variables according to your project configuration.*

## 🧠 How It Works

1. The user enters a question in the chatbot interface.
2. The frontend sends the question to the backend.
3. NLP utilities process and analyze the query.
4. The FAQ matcher searches for the most relevant answer.
5. The chatbot displays the matching response.
6. If no suitable answer is found, a fallback response is displayed.

## 📸 Project Screenshots

### Desktop Interface

![Desktop Chatbot](demo-desktop-initial.jpg)

### Chatbot Response

![Chatbot Answer](demo-desktop-answer.jpg)

### Mobile Interface

![Mobile Chatbot](demo-mobile-answer.jpg)

## 🧪 Testing

Run backend tests:

```bash
python -m pytest test_backend.py
```

Run JavaScript demo matcher tests:

```bash
node test_demo_matcher.js
```

## 🎯 Project Objective

The main objective of this project is to demonstrate how Artificial Intelligence and Natural Language Processing can be used to build an interactive chatbot that understands user questions and provides relevant answers automatically.

## 🔮 Future Improvements

- Integration with advanced AI language models.
- Voice-based chatbot interaction.
- Multilingual question answering.
- Database integration for dynamic FAQs.
- Admin dashboard to manage questions and answers.

## 👨‍💻 Developer

**Chaitanya Anasane**

Artificial Intelligence Intern – CodeAlpha

GitHub: [@chaitanyaanasane6-sys](https://github.com/chaitanyaanasane6-sys)

## 📜 Acknowledgement

This project was developed as part of the **CodeAlpha AI Internship Program** to gain practical experience in Artificial Intelligence, NLP, Python, and web application development.

---

⭐ If you find this project interesting, don't forget to star the repository!
