"""
Auto Unzipper - Automatically extracts compressed files from a monitored directory
Author: Antigravity AI
"""

import os
import sys
import time
import json
import logging
import zipfile
import shutil
from pathlib import Path
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Try to import optional libraries for additional archive formats
try:
    import py7zr
    SEVEN_ZIP_SUPPORT = True
except ImportError:
    SEVEN_ZIP_SUPPORT = False

try:
    import rarfile
    RAR_SUPPORT = True
except ImportError:
    RAR_SUPPORT = False


class Config:
    """Configuration manager for the auto-unzipper"""
    
    def __init__(self, config_file='config.json'):
        self.config_file = config_file
        self.config = self.load_config()
        
    def load_config(self):
        """Load configuration from JSON file"""
        try:
            with open(self.config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            logging.error(f"Config file '{self.config_file}' not found!")
            sys.exit(1)
        except json.JSONDecodeError as e:
            logging.error(f"Invalid JSON in config file: {e}")
            sys.exit(1)
    
    def get(self, key, default=None):
        """Get configuration value"""
        return self.config.get(key, default)


class ArchiveExtractor:
    """Handles extraction of various archive formats"""
    
    def __init__(self, config):
        self.config = config
        self.processing_files = set()  # Track files being processed
        self.existing_files = set()  # Track files that existed before app started
        
    def is_archive(self, file_path):
        """Check if file is a supported archive"""
        supported = self.config.get('supported_extensions', ['.zip'])
        return any(file_path.lower().endswith(ext) for ext in supported)
    
    def should_ignore(self, file_path):
        """Check if file matches ignore patterns"""
        ignore_patterns = self.config.get('ignore_patterns', [])
        file_name = os.path.basename(file_path)
        
        for pattern in ignore_patterns:
            if pattern.startswith('*.'):
                ext = pattern[1:]
                if file_name.endswith(ext):
                    return True
            elif pattern in file_name:
                return True
        return False
    
    def wait_for_file_ready(self, file_path, timeout=30):
        """Wait for file to be completely downloaded/copied"""
        initial_size = -1
        stable_count = 0
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                current_size = os.path.getsize(file_path)
                
                if current_size == initial_size:
                    stable_count += 1
                    if stable_count >= 3:  # File size stable for 3 checks
                        return True
                else:
                    stable_count = 0
                    initial_size = current_size
                
                time.sleep(1)
            except (OSError, FileNotFoundError):
                time.sleep(1)
                continue
        
        return False
    
    def get_extraction_path(self, archive_path):
        """Determine where to extract the archive"""
        archive_dir = os.path.dirname(archive_path)
        archive_name = Path(archive_path).stem  # Filename without extension
        
        # Check if we should use custom directory
        custom_dir = self.config.get('custom_extract_directory', '')
        if custom_dir and os.path.isdir(custom_dir):
            base_dir = custom_dir
        elif self.config.get('extract_to_same_folder', True):
            base_dir = archive_dir
        else:
            base_dir = archive_dir
        
        # Create subfolder with archive name if configured
        if self.config.get('create_subfolder_for_extraction', True):
            extract_path = os.path.join(base_dir, archive_name)
        else:
            extract_path = base_dir
        
        return extract_path
    
    def extract_zip(self, archive_path, extract_to):
        """Extract ZIP archive"""
        try:
            with zipfile.ZipFile(archive_path, 'r') as zip_ref:
                zip_ref.extractall(extract_to)
            return True
        except zipfile.BadZipFile:
            logging.error(f"Bad ZIP file: {archive_path}")
            return False
        except Exception as e:
            logging.error(f"Error extracting ZIP {archive_path}: {e}")
            return False
    
    def extract_7z(self, archive_path, extract_to):
        """Extract 7Z archive"""
        if not SEVEN_ZIP_SUPPORT:
            logging.warning(f"7z support not available. Install py7zr: pip install py7zr")
            return False
        
        try:
            with py7zr.SevenZipFile(archive_path, mode='r') as archive:
                archive.extractall(path=extract_to)
            return True
        except Exception as e:
            logging.error(f"Error extracting 7Z {archive_path}: {e}")
            return False
    
    def extract_rar(self, archive_path, extract_to):
        """Extract RAR archive"""
        if not RAR_SUPPORT:
            logging.warning(f"RAR support not available. Install rarfile: pip install rarfile")
            return False
        
        try:
            with rarfile.RarFile(archive_path) as rar_ref:
                rar_ref.extractall(extract_to)
            return True
        except Exception as e:
            logging.error(f"Error extracting RAR {archive_path}: {e}")
            return False
    
    def extract_archive(self, archive_path):
        """Main extraction method that handles all archive types"""
        
        # Check if this is an existing file (don't extract)
        if archive_path in self.existing_files:
            logging.info(f"Skipping existing file: {archive_path}")
            return
        
        # Check if already processing this file
        if archive_path in self.processing_files:
            logging.info(f"Already processing: {archive_path}")
            return
        
        # Add to processing set
        self.processing_files.add(archive_path)
        
        try:
            # Check if should ignore
            if self.should_ignore(archive_path):
                logging.info(f"Ignoring file (matches ignore pattern): {archive_path}")
                return
            
            # Wait for file to be ready
            logging.info(f"Waiting for file to be ready: {archive_path}")
            if not self.wait_for_file_ready(archive_path):
                logging.warning(f"File not ready after timeout: {archive_path}")
                return
            
            # Verify file still exists
            if not os.path.exists(archive_path):
                logging.warning(f"File disappeared: {archive_path}")
                return
            
            # Get extraction path
            extract_to = self.get_extraction_path(archive_path)
            
            # Create extraction directory
            os.makedirs(extract_to, exist_ok=True)
            
            logging.info(f"Extracting: {archive_path} -> {extract_to}")
            
            # Determine archive type and extract
            success = False
            if archive_path.lower().endswith('.zip'):
                success = self.extract_zip(archive_path, extract_to)
            elif archive_path.lower().endswith('.7z'):
                success = self.extract_7z(archive_path, extract_to)
            elif archive_path.lower().endswith('.rar'):
                success = self.extract_rar(archive_path, extract_to)
            else:
                logging.warning(f"Unsupported archive format: {archive_path}")
                return
            
            if success:
                logging.info(f"✓ Successfully extracted: {archive_path}")
                
                # Delete original archive if configured
                if self.config.get('delete_zip_after_extraction', False):
                    try:
                        os.remove(archive_path)
                        logging.info(f"✓ Deleted original archive: {archive_path}")
                    except Exception as e:
                        logging.error(f"Failed to delete archive {archive_path}: {e}")
            else:
                logging.error(f"✗ Failed to extract: {archive_path}")
                
        except Exception as e:
            logging.error(f"Unexpected error processing {archive_path}: {e}")
        finally:
            # Remove from processing set
            self.processing_files.discard(archive_path)


class ArchiveEventHandler(FileSystemEventHandler):
    """Handles file system events for archive files"""
    
    def __init__(self, extractor):
        self.extractor = extractor
        super().__init__()
    
    def on_created(self, event):
        """Called when a file is created"""
        if event.is_directory:
            return
        
        file_path = event.src_path
        logging.info(f"[EVENT] File created: {file_path}")
        
        # Check if it's an archive file
        if self.extractor.is_archive(file_path):
            logging.info(f"🎯 New archive detected: {file_path}")
            # Small delay to ensure file is created
            time.sleep(0.5)
            self.extractor.extract_archive(file_path)
        else:
            logging.debug(f"Not an archive file: {file_path}")
    
    def on_moved(self, event):
        """Called when a file is moved/renamed (browser downloads)"""
        if event.is_directory:
            return
        
        # Browser downloads often create temp files and rename them when done
        file_path = event.dest_path
        logging.info(f"[EVENT] File moved/renamed: {event.src_path} → {file_path}")
        
        # Check if it's an archive file
        if self.extractor.is_archive(file_path):
            logging.info(f"🎯 New archive detected (renamed/moved): {file_path}")
            # Small delay to ensure file is ready
            time.sleep(0.5)
            self.extractor.extract_archive(file_path)
        else:
            logging.debug(f"Not an archive file: {file_path}")
    
    def on_modified(self, event):
        """Called when a file is modified (catches some download completions)"""
        if event.is_directory:
            return
        
        file_path = event.src_path
        
        # Only process archive files and avoid repeated processing
        if self.extractor.is_archive(file_path):
            # Check if this file was recently created (within last 10 seconds)
            # This helps catch downloads that complete via modification instead of move
            try:
                file_age = time.time() - os.path.getmtime(file_path)
                if file_age < 10 and file_path not in self.extractor.processing_files:
                    # Check if file is not in existing files list
                    if file_path not in self.extractor.existing_files:
                        logging.info(f"[EVENT] Archive file modified (possible download completion): {file_path}")
                        # Give it extra time to ensure download is complete
                        time.sleep(2)
                        self.extractor.extract_archive(file_path)
            except (OSError, FileNotFoundError):
                pass


class AutoUnzipper:
    """Main application class"""
    
    def __init__(self, config_file='config.json'):
        self.config = Config(config_file)
        self.setup_logging()
        self.extractor = ArchiveExtractor(self.config)
        self.observer = None
        
    def setup_logging(self):
        """Configure logging"""
        log_file = self.config.get('log_file', 'unzipper.log')
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler(sys.stdout)
            ]
        )
    
    def scan_existing_files(self):
        """Scan for existing archive files in the watch directory"""
        watch_dir = self.config.get('watch_directory')
        
        if not watch_dir or not os.path.isdir(watch_dir):
            logging.error(f"Watch directory not found or invalid: {watch_dir}")
            return
        
        logging.info(f"Scanning existing files in: {watch_dir}")
        
        for file_name in os.listdir(watch_dir):
            file_path = os.path.join(watch_dir, file_name)
            
            if os.path.isfile(file_path) and self.extractor.is_archive(file_path):
                # Track existing files to skip them
                self.extractor.existing_files.add(file_path)
                logging.info(f"Tracking existing archive (will not extract): {file_path}")
    
    def start(self):
        """Start monitoring the directory"""
        watch_dir = self.config.get('watch_directory')
        
        if not watch_dir:
            logging.error("No watch directory specified in config!")
            sys.exit(1)
        
        # Create watch directory if it doesn't exist
        os.makedirs(watch_dir, exist_ok=True)
        
        logging.info("=" * 60)
        logging.info("Auto Unzipper Started")
        logging.info("=" * 60)
        logging.info(f"Watching directory: {watch_dir}")
        logging.info(f"Supported formats: {self.config.get('supported_extensions')}")
        logging.info(f"Delete after extraction: {self.config.get('delete_zip_after_extraction')}")
        logging.info(f"7z support: {'✓' if SEVEN_ZIP_SUPPORT else '✗'}")
        logging.info(f"RAR support: {'✓' if RAR_SUPPORT else '✗'}")
        logging.info("=" * 60)
        
        # Scan for existing files
        self.scan_existing_files()
        
        # Set up file system observer
        event_handler = ArchiveEventHandler(self.extractor)
        self.observer = Observer()
        self.observer.schedule(event_handler, watch_dir, recursive=False)
        self.observer.start()
        
        logging.info("✓ File system monitoring is ACTIVE")
        logging.info("Waiting for new archive files...")
        logging.info("=" * 60)
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            logging.info("Stopping Auto Unzipper...")
            self.observer.stop()
        
        self.observer.join()
        logging.info("Auto Unzipper stopped.")


def main():
    """Entry point"""
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║                    AUTO UNZIPPER v1.0                     ║
    ║           Automatic Archive Extraction Service            ║
    ║                                                           ║
    ║                   ✨ Built by Kabeer Ahmad ✨              ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    
    # Check if config file exists
    if not os.path.exists('config.json'):
        print("❌ Error: config.json not found!")
        print("Please create a config.json file in the same directory.")
        sys.exit(1)
    
    # Start the application
    app = AutoUnzipper('config.json')
    app.start()


if __name__ == "__main__":
    main()
