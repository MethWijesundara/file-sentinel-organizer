# 📂 File Sentinel: Auto-Organizer

A Python-based utility that monitors your **Downloads** folder in real-time and automatically sorts incoming files into categorized subfolders based on their extensions.

---

## ✨ Features
* **Real-time Monitoring:** Uses the 'watchdog' library to detect file changes instantly.
* **Automatic Categorization:** Group files into 'Documents' , 'Images' , 'Archives' , 'Videos' , and 'Data'.
* **Directory Management:** Automatically creates desitnation folders if they don't exist.
* **Error handling:** Safe execution that prevents crashes during file-in-use or permission conflicts.

---

## 🛠️ Prerequisites

Before running the script, ensure you have Python installed. You will also need the 'watchdog' library:

```bash
pip install watchdog

