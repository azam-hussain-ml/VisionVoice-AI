<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:080808,35:241044,70:5421A8,100:8B5CF6&height=190&section=header&text=%F0%9F%8E%99%EF%B8%8F%20VISIONVOICE%20AI&fontSize=34&fontColor=FFFFFF&fontAlignY=40&desc=AI%20%7C%20MACHINE%20LEARNING%20%7C%20SOFTWARE%20ENGINEERING&descSize=13&descAlignY=62" width="100%" />

[![GitHub](https://img.shields.io/badge/Author-Azam_Hussain-8B5CF6?style=for-the-badge&logo=github&logoColor=white)](https://github.com/azam-hussain-ml)
[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-6D28D9?style=for-the-badge&logo=vercel&logoColor=white)](https://azam-portfolio-pi.vercel.app)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/azam-hussain-681695325/)

</div>

---

# 🎙️ VisionVoice AI

A multi-modal AI assistant that can **chat**, **listen** to your voice, **speak** back, and **generate images** — all in a single clean interface.

Built with **Streamlit** and the **OpenAI API** (GPT-4o, Whisper, TTS, and GPT Image).

---

## ✨ Features

| Mode | What it does | Model used |
|------|--------------|------------|
| 💬 **Chat** | Text conversation with memory | GPT-4o-mini |
| 🎤 **Voice** | Speak → transcribe → reply → speak back | Whisper + GPT + TTS |
| 🎨 **Image** | Generate images from text prompts | GPT Image |

**Bonus:** Voice input works in any language — Whisper translates your speech to English automatically, and the assistant always replies in clear English.

---

## 🖼️ Demo

*(![alt text](image.png))*

---

## 🏗️ Architecture

```
┌─────────────────────────────┐
│        Streamlit UI         │
│  (Home · Chat · Voice · Img) │
└──────────────┬──────────────┘
               │
      ┌────────┴────────┐
      │   OpenAI API    │
      ├─────────────────┤
      │ GPT-4o   → Chat │
      │ Whisper  → STT  │
      │ TTS      → Voice│
      │ GPT Image→ Image│
      └─────────────────┘
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/azam-hussain-ml/VisionVoice-AI.git
cd VisionVoice-AI
```

### 2. Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your API key
Create a file named `.env` in the project folder and add:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### 5. Run the app
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501` 🎉

---

## 🛠️ Tech Stack

- **Frontend/Backend:** Streamlit
- **Language:** Python
- **AI Models:** OpenAI GPT-4o-mini, Whisper, TTS, GPT Image

---

## 📌 Notes

- Image generation uses OpenAI's **GPT Image** model (DALL-E 3 was retired from the API in May 2026).
- GPT Image may require **organization verification** in your OpenAI account before first use.
- Keep your `.env` file private — it is ignored by git for safety.

---

## 🗺️ Roadmap

- [ ] Add a smart router that auto-selects the right modality from a single prompt
- [ ] Support conversation context across all three modes
- [ ] Deploy a public live demo
- [ ] Add cost tracking per session

---

## 👤 Author

**Azam Hussain**
AI/ML Engineer
[LinkedIn](https://www.linkedin.com/in/azam-hussain-681695325) 
[GitHub](https://github.com/azam-hussain-ml)