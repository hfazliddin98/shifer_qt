# Disk Encryption System - AI Coding Instructions

## Project Overview
Desktop application for full disk encryption using AES-256, built with PyQt6 and the `cryptography` library. The UI is in **Uzbek language** (text, labels, messages) - maintain this throughout.

## Architecture

### Two-Layer Design
- **UI Layer** ([main.py](../main.py)): PyQt6 interface with thread-based async operations
- **Crypto Engine** ([crypto_container.py](../crypto_container.py)): Pure encryption logic with no UI dependencies

### Key Components
1. **DiskEncryption** (crypto_container.py): Core engine handling encryption/decryption
   - Uses Fernet (AES-128 CBC) from `cryptography` library  
   - Key derivation: PBKDF2-HMAC-SHA256 with 100,000 iterations
   - Salt stored in `.disk_encryption_salt` file at disk root
   - Encrypted files get `.encrypted` extension

2. **DiskWorker** (main.py): QThread worker for background operations
   - Prevents UI freezing during long operations
   - Emits `progress` signal for UI updates
   - Emits `finished` signal with success/failure status

3. **PasswordDialog** (main.py): Custom dialog with show/hide toggle
   - Eye emoji (👁/🙈) for password visibility control
   - Always use this instead of QInputDialog for password input

## Critical Patterns

### Thread-Based Async Operations
All disk operations **must** run in `DiskWorker` thread:
```python
self.worker = DiskWorker("encrypt", disk_path, password)
self.worker.progress.connect(self.on_progress)
self.worker.finished.connect(self.on_encrypt_finished)
self.worker.start()
```

Never call `DiskEncryption.encrypt_disk()` or `decrypt_disk()` directly from UI thread.

### Password Flow
1. Show `PasswordDialog` for input
2. For encryption: require password confirmation with second dialog
3. Validate passwords match before proceeding
4. Password validation happens during decryption attempt (Fernet throws exception)

### Progress Callback Pattern
```python
def encrypt_disk(self, disk_path, password, progress_callback):
    # Update every 10 files to avoid excessive signals
    if progress_callback and idx % 10 == 0:
        progress_callback(percent, f"Message in Uzbek")
```

## Uzbek Language Convention
All user-facing strings must be in Uzbek:
- Buttons: "Shiferlash" (Encrypt), "Ochish" (Decrypt), "Boshlash" (Start)
- Messages: "Muvaffaqiyat" (Success), "Xato" (Error), "Tayyor" (Ready)
- Status updates: "Shiferlandi", "Ochildi", "Topildi", "Tugallandi"

## Windows-Specific Code
- Disk detection uses `ctypes.windll.kernel32.GetLogicalDrives()`
- Drive type checking: Skip CD-ROMs (type 5)
- Use `shutil.disk_usage()` for cross-platform compatibility

## Error Handling
- Individual file failures are logged but don't stop batch operations
- Password validation happens implicitly via `cipher.decrypt()` exception
- Always return `(bool, str)` tuple from crypto operations for UI feedback

## Development Workflow
```bash
# Virtual environment in muhit/
.\muhit\Scripts\activate

# Run application
python main.py

# Dependencies
pip install PyQt6 cryptography
```

## When Adding Features
1. Add core logic to `DiskEncryption` class (no UI dependencies)
2. Create `DiskWorker` subclass if operation is long-running
3. Add UI controls in `MainWindow.init_ui()`
4. Connect signals/slots for async communication
5. Use `PasswordDialog` for any password input
6. Ensure all strings are in Uzbek
7. Update progress bar with meaningful percentages (0-100)

## Testing Considerations
- Test with various file types and sizes
- Verify encryption/decryption with long disk operations
- Check password mismatch handling
- Ensure UI remains responsive during operations
- Test with special characters in passwords (UTF-8 encoded)
