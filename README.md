# 🤖 Task Automation Scripts

A powerful **Python-based automation tool** that performs multiple real-world tasks such as file management, email extraction, and basic web scraping. This project was developed as part of the **CodeAlpha Python Internship**.

---

## 🚀 Features

### 📁 Task A: Move `.jpg` Files

* Moves all `.jpg` images from a source folder to a destination folder
* Automatically creates destination folder if it doesn’t exist
* Skips duplicate files to prevent overwriting

---

### 📧 Task B: Extract Email Addresses

* Extracts valid email addresses from a `.txt` file
* Uses **regex pattern matching** for accurate detection
* Removes duplicate emails
* Saves results in a new file (`extracted_emails.txt`)
* Includes demo mode for testing

---

### 🌐 Task C: Scrape Webpage Title

* Fetches webpage content using HTTP requests
* Extracts `<title>` tag using regex
* Handles connection errors and timeouts
* Saves title and timestamp to a file (`scraped_title.txt`)

---

## 🛠️ Technologies Used

* Python
* Built-in libraries:

  * `os`
  * `re`
  * `shutil`
  * `pathlib`
* External library:

  * `requests` (for web scraping)

---

## 📂 Project Structure

```id="lsk39d"
TaskAutomation.py   # Main script with multiple automation tasks
```

---

## ▶️ How to Run

1. Ensure Python is installed on your system
2. Install required library (if not already installed):

```bash id="kdp38d"
pip install requests
```

3. Run the script:

```bash id="j39dkf"
python TaskAutomation.py
```

---

## 🧑‍💻 How It Works

1. A menu is displayed with multiple task options:

   * A → Move `.jpg` files
   * B → Extract emails
   * C → Scrape webpage title
   * Q → Quit

2. User selects a task and provides required inputs

3. The script performs the task and displays results

4. Output files are saved automatically

---

## 💬 Example Usage

```id="29dk39"
Select task (A/B/C/Q): B
Use demo sample file? (y/n): y

Found 4 unique email(s):
→ support@codealpha.com
→ admin@example.org
→ alice.smith@gmail.com
→ bob.jones+work@company.co.uk
```

---

## 💡 Future Improvements

* 📂 Support for multiple file types (PNG, PDF, etc.)
* 📊 GUI interface using Tkinter or Streamlit
* 🔍 Advanced web scraping with BeautifulSoup
* 📥 Bulk file processing
* ☁️ Cloud integration (Google Drive / Dropbox)

---

## 🙌 Acknowledgment

This project was built during the **CodeAlpha Internship Program** to practice automation, file handling, and real-world Python scripting.

---

## 📌 Author

**Faryal Hyder**

This project is for educational purposes and free to use.
