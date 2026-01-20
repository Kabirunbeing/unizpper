# 📱 Auto-Unzipper for WhatsApp Images

## Quick Setup Guide

This guide is specifically for automatically extracting WhatsApp images and other ZIP files that download to your Downloads folder.

## 🎯 The Problem

When you download WhatsApp images at work, they often come as ZIP files and land directly in your Downloads folder. You have to manually extract each one - annoying!

## ✨ The Solution

Auto-Unzipper automatically detects and extracts these ZIP files **the moment they appear** in your Downloads folder.

## 🚀 How to Use

### Step 1: Start the Program

1. Navigate to the `dist` folder
2. Double-click `AutoUnzipper.exe`
3. You'll see a console window showing the program is running

### Step 2: That's It!

Now whenever you download a ZIP file (WhatsApp images, work files, anything):
- ✅ It's **automatically detected**
- ✅ It's **instantly extracted** to a folder with the same name
- ✅ The original ZIP file remains (unless you configure it to delete)

## 📋 Example Workflow

**Before Auto-Unzipper:**
1. Download `WhatsApp Images.zip` from work
2. Go to Downloads folder
3. Right-click → Extract All
4. Choose location
5. Click Extract
6. Finally access your images

**With Auto-Unzipper:**
1. Download `WhatsApp Images.zip` from work
2. ✨ **Done!** Images are already extracted to `Downloads\WhatsApp Images\`

## ⚙️ Configuration

The program is already configured for your Downloads folder (`F:\Downloads`). 

If you want to change settings, edit `config.json`:

```json
{
  "watch_directory": "F:\\Downloads",           // Folder to monitor
  "delete_zip_after_extraction": false,         // Keep original ZIP files
  "create_subfolder_for_extraction": true       // Extract to named folder
}
```

### Common Customizations

**Delete ZIP files after extraction:**
```json
"delete_zip_after_extraction": true
```

**Extract to a different location:**
```json
"custom_extract_directory": "F:\\Extracted Files"
```

## 🔄 Running on Startup

To have Auto-Unzipper start automatically when you log in:

1. Press `Win + R`
2. Type `shell:startup` and press Enter
3. Create a shortcut to `AutoUnzipper.exe` in this folder
4. Done! It will start automatically on login

## 📊 Checking What's Happening

Open `unzipper.log` in the `dist` folder to see all activity:

```
2026-01-20 18:45:23 - INFO - New archive detected: F:\Downloads\WhatsApp Images.zip
2026-01-20 18:45:25 - INFO - Extracting: F:\Downloads\WhatsApp Images.zip
2026-01-20 18:45:28 - INFO - ✓ Successfully extracted: F:\Downloads\WhatsApp Images.zip
```

## ❓ FAQ

**Q: Will it extract files that were already in Downloads before I started the program?**  
A: Yes! When you start the program, it scans for existing ZIP files and extracts them.

**Q: What if I'm downloading a large file?**  
A: The program waits for the download to complete before extracting. It checks that the file size is stable.

**Q: Can I stop it from extracting certain files?**  
A: Yes! Add patterns to `ignore_patterns` in `config.json`:
```json
"ignore_patterns": ["*.tmp", "*.part", "backup*"]
```

**Q: Does it work with 7Z and RAR files too?**  
A: Yes! It supports `.zip`, `.7z`, and `.rar` files.

**Q: How do I stop the program?**  
A: Just close the console window, or press `Ctrl+C`.

## 🎉 Enjoy Your Automated Workflow!

No more manual extraction - just download your WhatsApp images and they're ready to use!
