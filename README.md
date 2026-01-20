# 🗜️ Auto Unzipper

Automatically extracts compressed files (ZIP, 7Z, RAR) from a monitored directory. Perfect for automating your downloads folder!

## ✨ Features

- 🔍 **Automatic Detection**: Instantly detects and extracts ZIP files as soon as they appear in your Downloads folder
- ⚡ **Real-time Monitoring**: Watches a directory for new archive files and extracts them immediately
- 🎯 **Startup Scan**: Automatically processes any existing archives when the program starts
- 📦 **Multi-Format Support**: Handles ZIP, 7Z, and RAR archives
- ⚙️ **Highly Configurable**: Easy JSON-based configuration
- 🗑️ **Auto-Cleanup**: Optionally delete archives after extraction
- 📝 **Detailed Logging**: Track all extraction activities
- 🛡️ **Error Handling**: Gracefully handles corrupted or incomplete files
- 🚀 **Lightweight**: Minimal resource usage

## 🚀 Quick Start

### 1. Install Python

Make sure you have Python 3.7 or higher installed. Check with:

```bash
python --version
```

### 2. Install Dependencies

Open PowerShell or Command Prompt in the `unzipper` folder and run:

```bash
pip install -r requirements.txt
```

### 3. Configure

Edit `config.json` to set your preferences:

```json
{
  "watch_directory": "F:\\Downloads",
  "extract_to_same_folder": true,
  "delete_zip_after_extraction": false,
  "supported_extensions": [".zip", ".7z", ".rar"],
  "create_subfolder_for_extraction": true
}
```

### 4. Run

```bash
python auto_unzipper.py
```

The program will start monitoring your specified directory!

**How it works:**
- When you start the program, it scans for any existing ZIP files and extracts them
- While running, it automatically detects any new ZIP files (like WhatsApp images) and extracts them immediately
- No manual intervention needed - just download and it extracts!

## ⚙️ Configuration Options

| Option | Type | Description |
|--------|------|-------------|
| `watch_directory` | string | Directory to monitor for archive files |
| `extract_to_same_folder` | boolean | Extract to the same folder as the archive |
| `custom_extract_directory` | string | Custom extraction path (optional) |
| `delete_zip_after_extraction` | boolean | Delete archive after successful extraction |
| `supported_extensions` | array | File extensions to monitor (e.g., [".zip", ".7z"]) |
| `log_file` | string | Log file name |
| `create_subfolder_for_extraction` | boolean | Create a subfolder named after the archive |
| `ignore_patterns` | array | Patterns to ignore (e.g., ["*.tmp", "*.part"]) |

## 📋 Usage Examples

### Example 1: Basic Downloads Folder

```json
{
  "watch_directory": "C:\\Users\\YourName\\Downloads",
  "extract_to_same_folder": true,
  "delete_zip_after_extraction": false,
  "create_subfolder_for_extraction": true
}
```

When you download `project.zip` to your Downloads folder:
- It will be automatically extracted to `Downloads\project\`
- The original `project.zip` will remain

### Example 2: Auto-Cleanup Mode

```json
{
  "watch_directory": "F:\\Downloads",
  "extract_to_same_folder": true,
  "delete_zip_after_extraction": true,
  "create_subfolder_for_extraction": true
}
```

When you download `archive.zip`:
- Extracts to `Downloads\archive\`
- **Deletes** the original `archive.zip` after extraction

### Example 3: Centralized Extraction

```json
{
  "watch_directory": "F:\\Downloads",
  "extract_to_same_folder": false,
  "custom_extract_directory": "F:\\Extracted",
  "delete_zip_after_extraction": false,
  "create_subfolder_for_extraction": true
}
```

All archives from Downloads will be extracted to `F:\Extracted\`

## 🔧 Running as a Background Service

### Windows - Using Task Scheduler

1. Open **Task Scheduler**
2. Click **Create Basic Task**
3. Name it "Auto Unzipper"
4. Trigger: **When I log on**
5. Action: **Start a program**
   - Program: `python.exe` (full path, e.g., `C:\Python39\python.exe`)
   - Arguments: `auto_unzipper.py`
   - Start in: `F:\unzipper`
6. Finish and test!

### Windows - Using NSSM (Recommended)

1. Download [NSSM](https://nssm.cc/download)
2. Open PowerShell as Administrator:

```bash
nssm install AutoUnzipper "C:\Python39\python.exe" "F:\unzipper\auto_unzipper.py"
nssm start AutoUnzipper
```

### Linux/Mac - Using systemd

Create `/etc/systemd/system/auto-unzipper.service`:

```ini
[Unit]
Description=Auto Unzipper Service
After=network.target

[Service]
Type=simple
User=yourusername
WorkingDirectory=/path/to/unzipper
ExecStart=/usr/bin/python3 /path/to/unzipper/auto_unzipper.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable auto-unzipper
sudo systemctl start auto-unzipper
```

## 📊 Monitoring

Check the log file (`unzipper.log`) to see what's happening:

```
2026-01-19 19:45:23 - INFO - New archive detected: F:\Downloads\project.zip
2026-01-19 19:45:25 - INFO - Extracting: F:\Downloads\project.zip -> F:\Downloads\project
2026-01-19 19:45:28 - INFO - ✓ Successfully extracted: F:\Downloads\project.zip
```

## 🛠️ Troubleshooting

### Issue: "Module not found" error

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: RAR files not extracting

**Solution**: Install WinRAR and ensure `unrar.exe` is in your PATH, or install:
```bash
pip install rarfile
```

### Issue: Permission denied

**Solution**: Run as Administrator or check folder permissions

### Issue: Files not being detected

**Solution**: 
- Verify `watch_directory` path in `config.json`
- Check if file extension is in `supported_extensions`
- Look at `unzipper.log` for errors

## 🎯 Advanced Features

### Ignore Temporary Files

Add to `config.json`:

```json
{
  "ignore_patterns": ["*.tmp", "*.part", "*.crdownload"]
}
```

### Extract Only ZIP Files

```json
{
  "supported_extensions": [".zip"]
}
```

### Multiple Watch Directories

Run multiple instances with different config files:

```bash
python auto_unzipper.py --config config_downloads.json
python auto_unzipper.py --config config_work.json
```

## 📝 License

Free to use and modify!

## 🤝 Contributing

Feel free to submit issues or pull requests!

## ⚠️ Important Notes

- The program waits for files to finish downloading before extracting
- Large files may take a moment to be detected as "ready"
- Always test with `delete_zip_after_extraction: false` first!
- Keep backups of important archives

## 🎉 Enjoy Your Automated Workflow!

No more manually extracting files - just download and let Auto Unzipper handle the rest!
