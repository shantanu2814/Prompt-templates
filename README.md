   XAI_API_KEY=your_actual_xai_grok_api_key_here
   LLM_MODEL=grok-2
   ```

5. **Run Analysis**
   ```bash
   python main.py
   ```

---

## ☁️ Running on GitHub

### Option A: GitHub Codespaces
1. Add your API key as a secret in your repository: **Settings** → **Secrets and variables** → **Codespaces** → `XAI_API_KEY`.
2. Click **`< > Code`** → **Codespaces** → **Create codespace on main**.
3. In the web terminal, run:
   ```bash
   pip install -r requirements.txt
   python main.py
   ```

### Option B: GitHub Actions (Automated Runner)
1. Store your API key under **Settings** → **Secrets and variables** → **Actions** → `XAI_API_KEY`.
2. Push changes or manually launch the job from the **Actions** tab.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
