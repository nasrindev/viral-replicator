# ⚡ Viral Replicator — AI-Powered Content Generator

An AI Agent that automatically creates **viral-style LinkedIn posts** about AI, creativity, and innovation — using **Hugging Face models** and **LangChain**.  
This project demonstrates how AI can simulate viral content patterns and generate authentic, engaging posts ready for social media.

---

## 🎯 Project Goal

The goal of this project is to **analyze and replicate viral AI-related content** by combining:
- Natural language generation (NLG)
- Viral content structure analysis (hook → insight → CTA)
- AI agent automation

This project was developed as part of an **AI Engineer Task** focusing on creativity + technical implementation.

---

## 🧩 How It Works

1. **Research Phase**  
   - Analyzed top viral LinkedIn AI posts for tone, structure, and engagement.
   - Identified key emotional and persuasive triggers.

2. **AI Agent Phase**  
   - Built an agent using `LangChain` and a **Hugging Face Transformer model**.
   - The model generates human-like posts based on structured prompts.

3. **Automation & Output**  
   - Automatically saves generated posts into `viral_post.txt`.
   - Runs without requiring an OpenAI API key — works fully on Hugging Face.

---

## ⚙️ Tech Stack

- **Python 3.10+**
- **LangChain**
- **Hugging Face Transformers**
- **Torch**
- **dotenv** (for managing environment variables)

---

## 🚀 How to Run

### 1️⃣ Clone this repository
```bash
git clone https://github.com/nasrindev/viral-replicator.git
cd viral-replicator

📄 Example Output
🔥 Viral Post Generated:

🚀 AI is not just a buzzword, it's a game-changer for creators and innovators.
It helps us generate new ideas, solve complex problems, and unleash our potential. 🌟

AI is not a threat — it's a partner that amplifies our voice and creativity. 🙌
Join us in embracing AI and shaping the future together. 💪 #AI #Creativity #Innovation


🧠 Improvements & Future Ideas

Add emotion detection for tone matching.

Include audience-targeted personalization.

Implement multi-platform optimization (LinkedIn, X, Threads).
