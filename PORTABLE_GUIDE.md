# 📦 Creating a Portable Version (No Python Required)

This guide shows you how to create a standalone `.exe` file that can run on **any Windows PC without Python installed**.

## 🔨 Building the Executable

### On a PC with Python (One-Time Setup):

1. **Run the build script:**
   ```bash
   build_exe.bat
   ```

2. **Wait for the build to complete** (takes 2-5 minutes)

3. **Find your executable:**
   - Location: `dist\AutoUnzipper.exe`
   - This is a standalone program!

## 📤 Deploying to Other PCs

### What to Copy:

Copy the entire `dist` folder to the target PC. It contains:
- `AutoUnzipper.exe` - The standalone program
- `config.json` - Configuration file

### On the Target PC (No Python Needed):

1. **Copy the `dist` folder** to any location (e.g., `C:\AutoUnzipper`)

2. **Edit `config.json`** to set your watch directory:
   ```json
   {
     "watch_directory": "C:\\Users\\YourName\\Downloads"
   }
   ```

3. **Run `AutoUnzipper.exe`**
   - Double-click to start
   - That's it! No installation needed!

## 🚀 Auto-Start on Windows Boot

### Method 1: Startup Folder (Easiest)

1. Press `Win + R`
2. Type: `shell:startup` and press Enter
3. Create a shortcut to `AutoUnzipper.exe` in this folder
4. Done! It will start automatically when you log in

### Method 2: Task Scheduler (More Control)

1. Open **Task Scheduler**
2. Click **Create Basic Task**
3. Name: "Auto Unzipper"
4. Trigger: **When I log on**
5. Action: **Start a program**
   - Program: `C:\AutoUnzipper\AutoUnzipper.exe`
6. Finish!

## 📋 Distribution Checklist

When sharing with others, provide:

```
dist/
├── AutoUnzipper.exe    ← The main program
└── config.json         ← Configuration (edit this!)
```

### Instructions for Recipients:

1. **Extract the folder** to any location
2. **Edit `config.json`** - Set your download folder path
3. **Run `AutoUnzipper.exe`** - Double-click to start
4. **Test it** - Download a ZIP file to your watch folder
5. **(Optional)** Add to startup folder for auto-start

## ⚠️ Important Notes

### File Size:
- The `.exe` file will be **15-25 MB** (includes Python runtime)
- This is normal for standalone Python executables

### Antivirus Warnings:
- Some antivirus software may flag PyInstaller executables
- This is a **false positive** (common with PyInstaller)
- You can:
  - Add an exception in your antivirus
  - Build with code signing (advanced)
  - Share the source code for transparency

### Windows Defender:
If Windows Defender blocks it:
1. Go to **Windows Security** → **Virus & threat protection**
2. Click **Manage settings**
3. Add an exclusion for the `AutoUnzipper.exe` file

## 🔄 Updating the Program

To update on target PCs:
1. Build a new `.exe` on your development PC
2. Copy the new `AutoUnzipper.exe` to the target PC
3. Keep the existing `config.json` (preserves settings)

## 🎁 Creating a Distribution Package

### For Easy Sharing:

1. **Create a ZIP file** containing:
   ```
   AutoUnzipper-Portable.zip
   ├── AutoUnzipper.exe
   ├── config.json
   └── README.txt (simple instructions)
   ```

2. **Share this ZIP file** - Recipients just extract and run!

### Sample README.txt:

```
AUTO UNZIPPER - Portable Edition
=================================

QUICK START:
1. Edit config.json - Set your download folder path
2. Run AutoUnzipper.exe
3. Download ZIP files to your watch folder - they auto-extract!

CONFIGURATION:
Open config.json and change:
  "watch_directory": "C:\\Users\\YourName\\Downloads"

Use double backslashes (\\) in paths!

STOP THE PROGRAM:
Close the window or press Ctrl+C

QUESTIONS?
See the full documentation at: [your link]
```

## 🛠️ Troubleshooting

### "Missing DLL" Error:
- Rebuild with: `pyinstaller --onefile --hidden-import=pkg_name`

### "Program Won't Start":
- Check if antivirus is blocking it
- Run as Administrator (right-click → Run as administrator)

### "Can't Find config.json":
- Make sure `config.json` is in the **same folder** as `AutoUnzipper.exe`

## 💡 Advanced: Silent Background Mode

To run completely hidden in the background:

1. **Rebuild with `--noconsole` flag:**
   ```bash
   pyinstaller --onefile --noconsole --name="AutoUnzipper" auto_unzipper.py
   ```

2. **Result**: No console window appears (runs silently)
3. **Check activity**: Look at `unzipper.log` file

## ✅ Benefits of Portable Version

✅ **No Python required** on target PCs  
✅ **Single file** distribution  
✅ **No installation** needed  
✅ **Easy to deploy** across multiple PCs  
✅ **Runs from USB** drive if needed  
✅ **Perfect for** non-technical users  

---

**Ready to build?** Run `build_exe.bat` and you'll have a portable version in minutes! 🚀
