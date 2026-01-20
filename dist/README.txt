AUTO UNZIPPER - Portable Edition
=================================

✅ NO PYTHON INSTALLATION REQUIRED!

QUICK START:
============

1. EDIT CONFIG.JSON
   - Open config.json with Notepad
   - Change "watch_directory" to your folder path
   - Example: "C:\\Users\\YourName\\Downloads"
   - IMPORTANT: Use double backslashes (\\)

2. RUN AutoUnzipper.exe
   - Double-click AutoUnzipper.exe
   - A window will open showing the program is running
   - It will automatically extract any existing ZIP files in the folder
   - Then it monitors for new ZIP files

3. TEST IT
   - Download any ZIP file to your watch folder
   - It will automatically extract!
   - Perfect for WhatsApp images and work files!

4. STOP THE PROGRAM
   - Close the window or press Ctrl+C

📱 FOR WHATSAPP IMAGES: See WHATSAPP_GUIDE.md for a detailed guide!


CONFIGURATION OPTIONS:
======================

Open config.json to customize:

{
  "watch_directory": "C:\\Users\\YourName\\Downloads",
  "extract_to_same_folder": true,
  "delete_zip_after_extraction": false,
  "supported_extensions": [".zip", ".7z", ".rar"],
  "create_subfolder_for_extraction": true
}

- watch_directory: Folder to monitor for ZIP files
- extract_to_same_folder: Extract in the same location
- delete_zip_after_extraction: Delete ZIP after extracting (be careful!)
- create_subfolder_for_extraction: Create a folder for extracted files


AUTO-START ON WINDOWS BOOT:
============================

Option 1: Startup Folder (Easiest)
1. Press Win+R
2. Type: shell:startup
3. Press Enter
4. Create a shortcut to AutoUnzipper.exe in this folder
5. Done! It will start when you log in

Option 2: Task Scheduler
1. Open Task Scheduler
2. Create Basic Task
3. Name: "Auto Unzipper"
4. Trigger: "When I log on"
5. Action: Start AutoUnzipper.exe


TROUBLESHOOTING:
================

❌ "Windows protected your PC" message?
   → Click "More info" → "Run anyway"
   → This is normal for new executables

❌ Antivirus blocking it?
   → Add an exception for AutoUnzipper.exe
   → This is a false positive (common with PyInstaller)

❌ "Can't find config.json"?
   → Make sure config.json is in the SAME folder as AutoUnzipper.exe

❌ Files not extracting?
   → Check unzipper.log for error messages
   → Verify your watch_directory path is correct


WHAT'S INCLUDED:
================

AutoUnzipper.exe - The main program (no Python needed!)
config.json      - Configuration file (edit this!)
unzipper.log     - Activity log (created when you run it)


SUPPORTED FORMATS:
==================

✅ ZIP files (.zip)
✅ 7-Zip files (.7z)
✅ RAR files (.rar)


FEATURES:
=========

✅ Real-time monitoring
✅ Automatic extraction
✅ Smart file detection (waits for downloads to complete)
✅ Detailed logging
✅ Configurable behavior
✅ No installation required
✅ Portable - run from anywhere!


NEED HELP?
==========

Check unzipper.log for detailed information about what's happening.

The log shows:
- When files are detected
- Extraction progress
- Any errors that occur


VERSION: 1.0
CREATED: 2026
