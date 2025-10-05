
# 🏎️ GTA V DLC List Updater (Lazy Edition™)

Tired of manually typing `<Item>dlcpacks:\coolcar\</Item>` every time you add a new mod?
Same here. That’s why this small Python script does it for you — fast, automatic, and painless.
You just chill while it writes your `dlclist.xml` content like a pro 🕶️

---

## 💡 What This Tool Does

This script **looks inside your GTA V `dlcpacks` folder**, grabs all the folder names (your mods),
and creates a ready-to-paste list for your `dlclist.xml` file.

Basically:
👉 You add mods →
👉 Script scans your folder →
👉 You get a text file with all `<Item>...</Item>` lines ready to go.

No more missing commas, missing slashes, or late-night XML headaches 😅

---

## ⚙️ How to Use It (Step-by-Step)

1. **Install Python 3** if you don’t already have it.
   You can download it from [python.org](https://www.python.org/downloads/).

2. **Open the script** (`main.py`) in any text editor.

3. **Find this line:**

   ```python
   path_to_file = r"your-path-here"
   ```

   Replace `"your-path-here"` with the **full path** to your GTA V DLC packs folder.
   Example:

   ```python
   path_to_file = r"C:\Users\H\Desktop\Grand Theft Auto V\mods\update\x64\dlcpacks"
   ```

4. **Run the script:**

   ```bash
   python main.py
   ```

5. The script will:

   * Scan your DLC folders
   * Generate a file called **`dlclist.txt`** in the same directory
   * Print the total number of found folders
   * Show you which DLCs were added

---

## 📋 What to Do Next

1. Open the file:

   ```
   dlclist.txt
   ```

   (It’s just plain text — open it with Notepad or anything.)

2. Copy **everything inside it**.

3. Paste it into this XML file:

   ```
   C:\Users\H\Desktop\Grand Theft Auto V\mods\update\update.rpf\common\data\dlclist.xml
   ```

   Replace the old contents completely.

4. Save and close — you’re done! 🎉

Now launch GTA V and enjoy all your mods without touching XMLs again.

---

## 💬 Extra Notes

* The script *overwrites the XML list completely*, keeping the base GTA DLCs and adding your mods on top.
* It’s fully offline — no internet, no spying, no Rockstar tears.
* Works best if you keep your mod folder names clean (no weird symbols).

---

## ❤️ Made For

Players who:

* Love modding
* Hate repetitive typing
* And believe in automation, not frustration 😎

---

Would you like me to make this README look **extra polished and styled for GitHub (with emojis, sections, and colors using Markdown tricks)** or keep it plain text–friendly for local distribution (like inside your project folder)?
