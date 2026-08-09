# 🎥 YouTube Analyzer using Agno

An AI-powered **YouTube Video Analyzer** built with **Python, Agno, Groq, and Streamlit**. The application uses an AI agent to analyze YouTube video content and provide concise summaries, key insights, and intelligent answers based on the video.

## 🚀 Features

* 🎬 Analyze YouTube videos using a video URL
* 🤖 AI Agent powered by **Agno**
* 🧠 LLM inference using **Groq**
* ⚡ Fast responses using LLaMA models
* 📝 Generate video summaries
* 🔍 Extract important information and key insights
* 💬 Ask questions about video content
* 🌐 Interactive Streamlit interface
* 🔐 Secure API key management using `.env`

## 🛠️ Technologies Used

| Technology    | Purpose                         |
| ------------- | ------------------------------- |
| Python        | Application development         |
| Agno          | AI Agent framework              |
| Groq          | LLM inference                   |
| LLaMA         | Large Language Model            |
| YouTube Tools | YouTube video analysis          |
| Streamlit     | Web interface                   |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
Youtube_AnalyzerUsing-Agno-for-Agentic-AI/
│
├── ui.py
├── youtube_analyzer.py
├── .gitignore
├── requirements.txt
├── .env
└── README.md
```

### `youtube_analyzer.py`

Contains the main AI Agent responsible for analyzing YouTube video content using Agno, YouTube tools, and the Groq LLM.

### `ui.py`

Provides the Streamlit-based user interface through which users can submit YouTube URLs and interact with the analyzer.

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/pradeepfckumar/Youtube_AnalyzerUsing-Agno-for-Agentic-AI.git
```

Navigate into the project:

```bash
cd Youtube_AnalyzerUsing-Agno-for-Agentic-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

For macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 🔑 API Key Configuration

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

> ⚠️ **Never commit your ****`.env`**** file to GitHub.** Make sure `.env` is included in `.gitignore`.

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run ui.py
```

After starting the application, Streamlit will provide a local URL such as:

```text
http://localhost:8501
```

Open the URL in your browser.

## 🔄 How It Works

```text
YouTube URL
     │
     ▼
Streamlit Interface
     │
     ▼
YouTube Tools
     │
     ▼
Agno AI Agent
     │
     ▼
Groq / LLaMA Model
     │
     ▼
Video Analysis
     │
     ├── Summary
     ├── Key Insights
     └── Question & Answer
```

### Workflow

1. User enters a YouTube video URL.
2. The Streamlit application receives the URL.
3. The Agno agent uses YouTube tools to access relevant video information.
4. The content is passed to the Groq-powered LLaMA model.
5. The AI agent analyzes the content.
6. The application returns the generated response through the Streamlit interface.

## 💡 Use Cases

This project can be useful for:

* 📚 Educational video summarization
* 🎓 Lecture and tutorial analysis
* 🔬 Research and information gathering
* 🎙️ Podcast analysis
* 📰 News video analysis
* 📖 Learning from long-form YouTube content
* ⏱️ Quickly understanding lengthy videos
* 💬 Video-based question answering

## 🔮 Future Improvements

Planned improvements include:

* [ ] Timestamp-based summaries
* [ ] YouTube playlist analysis
* [ ] Automatic chapter generation
* [ ] Multi-language support
* [ ] Downloadable PDF reports
* [ ] Conversation history
* [ ] Video sentiment analysis
* [ ] Topic extraction
* [ ] Deployment to Streamlit Cloud
* [ ] Support for multiple AI models

## 🔒 Security

API keys and other sensitive information should never be committed to the repository.

Use environment variables:

```env
GROQ_API_KEY=your_api_key
```

And keep `.env` in `.gitignore`:

```gitignore
.env
venv/
__pycache__/
```

## 📸 Application

The application provides a simple interface where users can enter a YouTube URL and interact with the AI-powered analyzer.

## 👨‍💻 Author

**Pradeep Kumar**

AI/ML Engineer

**Areas of Interest:**

* Artificial Intelligence
* Machine Learning
* Generative AI
* LLMs
* AI Agents
* RAG
* Deep Learning
* Python

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.

---

**Built with Python, Agno, Groq, LLaMA, and Streamlit. 🚀**
