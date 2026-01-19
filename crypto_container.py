"""
Disk Encryption Engine - Full Disk Encryption
Encrypts/Decrypts entire disk partitions with all files and folders
"""
import os
import shutil
import base64
import json
import uuid
import platform
import hashlib
import ctypes
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Tuple, Callable, List, Dict
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
from cryptography.fernet import Fernet


class DiskEncryption:
    """Manages full disk encryption"""
    
    SALT_SIZE = 16
    ITERATIONS = 100000
    ENCRYPTED_EXT = ".encrypted"
    SALT_FILE = ".disk_encryption_salt"
    SECURITY_FILE = ".disk_security_metadata"
    
    def __init__(self):
        self.backend = default_backend()
    
    def _hide_file(self, file_path: str):
        """Cross-platform: faylni yashirish"""
        try:
            if os.name == 'nt':  # Windows
                FILE_ATTRIBUTE_HIDDEN = 0x02
                FILE_ATTRIBUTE_SYSTEM = 0x04
                ctypes.windll.kernel32.SetFileAttributesW(file_path, FILE_ATTRIBUTE_HIDDEN | FILE_ATTRIBUTE_SYSTEM)
            else:  # Linux/macOS
                # Unix-like sistemalarda . bilan boshlanuvchi fayllar yashirin
                if not os.path.basename(file_path).startswith('.'):
                    dir_name = os.path.dirname(file_path)
                    base_name = os.path.basename(file_path)
                    hidden_path = os.path.join(dir_name, '.' + base_name)
                    if file_path != hidden_path:
                        os.rename(file_path, hidden_path)
                        return hidden_path
                # Qo'shimcha: chmod bilan faylni faqat root da ko'rinadigan qilish
                os.chmod(file_path, 0o000)  # Hech kim o'qiy olmaydi
        except Exception as e:
            print(f"File hide error: {e}")
        return file_path
    
    def _unhide_file(self, file_path: str):
        """Cross-platform: faylni ko'rinadigan qilish"""
        try:
            if os.name == 'nt':  # Windows
                FILE_ATTRIBUTE_NORMAL = 0x80
                ctypes.windll.kernel32.SetFileAttributesW(file_path, FILE_ATTRIBUTE_NORMAL)
            else:  # Linux/macOS
                # . bilan boshlanuvchi faylni oddiy qilish
                if os.path.basename(file_path).startswith('.'):
                    dir_name = os.path.dirname(file_path)
                    base_name = os.path.basename(file_path)[1:]  # . ni olib tashlash
                    normal_path = os.path.join(dir_name, base_name)
                    if os.path.exists(file_path):
                        os.rename(file_path, normal_path)
                        file_path = normal_path
                # Permissions ni qaytarish
                os.chmod(file_path, 0o644)  # Owner read/write, others read
        except Exception as e:
            print(f"File unhide error: {e}")
        return file_path
    
    def _make_disk_readonly(self, disk_path: str):
        """Shiferlangan diskni bloklash - faqat bu dastur ochishi mumkin"""
        try:
            if os.name == 'nt':  # Windows
                import subprocess
                # icacls orqali disk access ni butunlay bloklash
                # O'qish va yozishni bloklash - faqat SYSTEM
                subprocess.run([
                    'icacls', disk_path, '/deny', 'Everyone:(OI)(CI)RW'
                ], capture_output=True, shell=True)
                
                # Qo'shimcha: Read-only + Hidden attribute
                FILE_ATTRIBUTE_READONLY = 0x01
                FILE_ATTRIBUTE_HIDDEN = 0x02
                ctypes.windll.kernel32.SetFileAttributesW(disk_path, FILE_ATTRIBUTE_READONLY | FILE_ATTRIBUTE_HIDDEN)
            else:  # Linux/macOS
                # Hech kim o'qiy olmaydi, faqat owner dastur orqali
                os.chmod(disk_path, 0o000)  # Hech qanday access yo'q
        except Exception as e:
            print(f"Make readonly error: {e}")
    
    def _make_disk_writable(self, disk_path: str):
        """Diskni qayta ochish mumkin qilish"""
        try:
            if os.name == 'nt':  # Windows
                import subprocess
                # icacls orqali disk access ni qaytarish
                subprocess.run([
                    'icacls', disk_path, '/remove:d', 'Everyone'
                ], capture_output=True, shell=True)
                
                # Normal attribute
                FILE_ATTRIBUTE_NORMAL = 0x80
                ctypes.windll.kernel32.SetFileAttributesW(disk_path, FILE_ATTRIBUTE_NORMAL)
            else:  # Linux/macOS
                os.chmod(disk_path, 0o755)  # Read + Write + Execute
        except Exception as e:
            print(f"Make writable error: {e}")
    
    def _grant_temp_access(self, disk_path: str):
        """Temporary: bu dastur uchun o'qish huquqi"""
        try:
            if os.name == 'nt':  # Windows
                import subprocess
                # Faqat shu jarayon uchun access
                current_user = os.getlogin()
                subprocess.run([
                    'icacls', disk_path, '/grant', f'{current_user}:(OI)(CI)R'
                ], capture_output=True, shell=True)
            else:  # Linux/macOS
                os.chmod(disk_path, 0o500)  # Faqat owner o'qiy oladi
        except Exception as e:
            print(f"Temp access error: {e}")
    
    def _revoke_temp_access(self, disk_path: str):
        """Temporary access ni olib tashlash"""
        try:
            if os.name == 'nt':  # Windows
                import subprocess
                current_user = os.getlogin()
                subprocess.run([
                    'icacls', disk_path, '/remove:g', current_user
                ], capture_output=True, shell=True)
            else:  # Linux/macOS
                os.chmod(disk_path, 0o000)  # Qayta bloklash
        except Exception as e:
            print(f"Revoke access error: {e}")
    
    def get_hardware_id(self) -> str:
        """Kompyuter hardware ID sini olish"""
        try:
            # MAC address + Platform ma'lumotlari
            mac = uuid.getnode()
            system = platform.uname()
            hw_string = f"{mac}-{system.machine}-{system.processor}-{system.system}"
            return hashlib.sha256(hw_string.encode()).hexdigest()
        except:
            return "unknown"
    
    def create_security_metadata(self, disk_path: str, max_attempts: int = 3, 
                                 enable_hardware_binding: bool = False,
                                 expiry_days: Optional[int] = None) -> bool:
        """Xavfsizlik metadata yaratish"""
        try:
            metadata = {
                "max_attempts": max_attempts,
                "current_attempts": 0,
                "enable_hardware_binding": enable_hardware_binding,
                "hardware_id": self.get_hardware_id() if enable_hardware_binding else None,
                "created_date": datetime.now().isoformat(),
                "expiry_days": expiry_days,
                "expiry_date": (datetime.now() + timedelta(days=expiry_days)).isoformat() if expiry_days else None,
                "is_locked": False
            }
            
            security_file = os.path.join(disk_path, self.SECURITY_FILE)
            with open(security_file, 'w') as f:
                json.dump(metadata, f)
            
            # Security faylini yashirish
            self._hide_file(security_file)
            
            return True
        except Exception as e:
            print(f"Security metadata yaratishda xato: {e}")
            return False
    
    def load_security_metadata(self, disk_path: str) -> Optional[Dict]:
        """Xavfsizlik metadata ni yuklash"""
        try:
            security_file = os.path.join(disk_path, self.SECURITY_FILE)
            if not os.path.exists(security_file):
                return None
            
            with open(security_file, 'r') as f:
                return json.load(f)
        except:
            return None
    
    def save_security_metadata(self, disk_path: str, metadata: Dict) -> bool:
        """Xavfsizlik metadata ni saqlash"""
        try:
            security_file = os.path.join(disk_path, self.SECURITY_FILE)
            with open(security_file, 'w') as f:
                json.dump(metadata, f)
            return True
        except:
            return False
    
    def check_security(self, disk_path: str, password: str) -> Tuple[bool, str]:
        """Xavfsizlik tekshiruvlarini bajarish"""
        metadata = self.load_security_metadata(disk_path)
        
        if not metadata:
            # Eski disk, security yo'q
            return True, "OK"
        
        # 1. Lock tekshiruvi
        if metadata.get("is_locked", False):
            return False, "⛔ Disk bloklangan! Maksimal urinishlar soni oshib ketdi!\n\nMa'lumotlar xavfsizlik uchun bloklangan."
        
        # 2. Expiry tekshiruvi
        if metadata.get("expiry_date"):
            expiry = datetime.fromisoformat(metadata["expiry_date"])
            if datetime.now() > expiry:
                # Self-destruct
                self._self_destruct(disk_path)
                return False, "⏰ Disk muddati o'tgan!\n\nXavfsizlik uchun barcha ma'lumotlar o'chirildi."
        
        # 3. Hardware binding tekshiruvi
        if metadata.get("enable_hardware_binding", False):
            current_hw = self.get_hardware_id()
            saved_hw = metadata.get("hardware_id")
            if current_hw != saved_hw:
                # Self-destruct
                self._self_destruct(disk_path)
                return False, "🖥️ Xavfsizlik xatosi!\n\nBu disk faqat boshqa kompyuterda ochiladi.\nMa'lumotlar xavfsizlik uchun o'chirildi."
        
        return True, "OK"
    
    def increment_failed_attempts(self, disk_path: str) -> Tuple[bool, int]:
        """Noto'g'ri parol urinishlarini oshirish"""
        metadata = self.load_security_metadata(disk_path)
        
        if not metadata:
            return True, 0  # Security yo'q
        
        metadata["current_attempts"] += 1
        current = metadata["current_attempts"]
        max_attempts = metadata.get("max_attempts", 3)
        
        if current >= max_attempts:
            # Maksimal urinishlar oshdi - Self-destruct!
            metadata["is_locked"] = True
            self.save_security_metadata(disk_path, metadata)
            self._self_destruct(disk_path)
            return False, current
        
        self.save_security_metadata(disk_path, metadata)
        return True, current
    
    def reset_failed_attempts(self, disk_path: str):
        """Muvaffaqiyatli kirish - counter ni reset qilish"""
        metadata = self.load_security_metadata(disk_path)
        if metadata:
            metadata["current_attempts"] = 0
            self.save_security_metadata(disk_path, metadata)
    
    def _self_destruct(self, disk_path: str):
        """Self-destruct - Salt va security fayllarini o'chirish"""
        try:
            # Salt faylini o'chirish
            salt_file = os.path.join(disk_path, self.SALT_FILE)
            if os.path.exists(salt_file):
                os.remove(salt_file)
            
            # Security faylini o'chirish
            security_file = os.path.join(disk_path, self.SECURITY_FILE)
            if os.path.exists(security_file):
                os.remove(security_file)
            
            print("Self-destruct: Ma'lumotlar xavfsizlik uchun o'chirildi.")
        except Exception as e:
            print(f"Self-destruct xato: {e}")
    
    def _derive_key(self, password: str, salt: bytes) -> bytes:
        """Derive encryption key from password"""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=self.ITERATIONS,
            backend=self.backend
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key
    
    def get_available_disks(self) -> List[Dict[str, str]]:
        """Get list of available disk drives"""
        disks = []
        
        if os.name == 'nt':  # Windows
            import string
            from ctypes import windll
            
            drives = []
            bitmask = windll.kernel32.GetLogicalDrives()
            for letter in string.ascii_uppercase:
                if bitmask & 1:
                    drives.append(f"{letter}:")
                bitmask >>= 1
            
            for drive in drives:
                try:
                    total, used, free = shutil.disk_usage(drive)
                    drive_type = windll.kernel32.GetDriveTypeW(drive + "\\")
                    
                    # Skip CD-ROM drives (5)
                    if drive_type == 5:
                        continue
                    
                    fs_type = "NTFS"  # Default assumption
                    
                    disks.append({
                        'name': drive,
                        'filesystem': fs_type,
                        'size': f"{total // (1024**3)} GB",
                        'usage': f"{used // (1024**3)} GB ishlatilgan / {free // (1024**3)} GB bo'sh"
                    })
                except:
                    pass
        else:  # Linux/Unix
            import psutil
            partitions = psutil.disk_partitions()
            for partition in partitions:
                try:
                    usage = psutil.disk_usage(partition.mountpoint)
                    disks.append({
                        'name': partition.mountpoint,
                        'filesystem': partition.fstype,
                        'size': f"{usage.total // (1024**3)} GB",
                        'usage': f"{usage.used // (1024**3)} GB ishlatilgan / {usage.free // (1024**3)} GB bo'sh"
                    })
                except:
                    pass
        
        return disks
    
    def encrypt_disk(
        self,
        disk_path: str,
        password: str,
        progress_callback: Optional[Callable] = None
    ) -> Tuple[bool, str]:
        """
        Encrypt entire disk partition
        
        Args:
            disk_path: Disk path (e.g., "D:" on Windows or "/mnt/disk" on Linux)
            password: Encryption password
            progress_callback: Optional callback(percent, message)
        
        Returns:
            (success, message)
        """
        try:
            if not os.path.exists(disk_path):
                return False, f"Disk topilmadi: {disk_path}"
            
            # Generate salt
            salt = os.urandom(self.SALT_SIZE)
            
            # Derive key
            key = self._derive_key(password, salt)
            cipher = Fernet(key)
            
            # Save salt file
            salt_file = os.path.join(disk_path, self.SALT_FILE)
            with open(salt_file, 'wb') as f:
                f.write(salt)
            
            # Salt faylini yashirish
            self._hide_file(salt_file)
            
            # Create default security metadata (agar encrypt qilinayotgan bo'lsa)
            # Bu default sozlamalar - foydalanuvchi keyinchalik o'zgartirishi mumkin
            if not os.path.exists(os.path.join(disk_path, self.SECURITY_FILE)):
                self.create_security_metadata(disk_path, max_attempts=3, 
                                             enable_hardware_binding=False, 
                                             expiry_days=None)
            
            if progress_callback:
                progress_callback(5, "Salt va xavfsizlik fayllari saqlandi...")
            
            # Get all files recursively
            all_files = []
            for root, dirs, files in os.walk(disk_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    # Skip salt file and already encrypted files
                    if file != self.SALT_FILE and not file.endswith(self.ENCRYPTED_EXT):
                        all_files.append(file_path)
            
            total_files = len(all_files)
            if total_files == 0:
                return False, "Disk bo'sh yoki barcha fayllar allaqachon shiferlangan!"
            
            if progress_callback:
                progress_callback(10, f"Topildi: {total_files} ta fayl...")
            
            # Encrypt each file
            encrypted_count = 0
            for idx, file_path in enumerate(all_files):
                try:
                    # Read file
                    with open(file_path, 'rb') as f:
                        data = f.read()
                    
                    # Encrypt
                    encrypted_data = cipher.encrypt(data)
                    
                    # Write encrypted file
                    encrypted_path = file_path + self.ENCRYPTED_EXT
                    with open(encrypted_path, 'wb') as f:
                        f.write(encrypted_data)
                    
                    # Shiferlangan faylni yashirish
                    self._hide_file(encrypted_path)
                    
                    # Remove original
                    os.remove(file_path)
                    
                    encrypted_count += 1
                    percent = 10 + int((idx / total_files) * 85)
                    
                    if progress_callback and idx % 10 == 0:
                        progress_callback(percent, f"Shiferlandi: {encrypted_count}/{total_files}")
                
                except Exception as e:
                    # Log error but continue
                    print(f"Fayl shiferlanmadi: {file_path} - {str(e)}")
            
            if progress_callback:
                progress_callback(100, f"Tugallandi! {encrypted_count} ta fayl shiferlandi")
            
            # Diskni read-only qilish - yangi fayl qo'shish bloklangan
            self._make_disk_readonly(disk_path)
            
            return True, f"Disk muvaffaqiyatli shiferlandi!\n{encrypted_count} ta fayl shiferlandi.\n\n⚠️ Disk read-only rejimida - yangi fayl qo'shib bo'lmaydi!"
        
        except Exception as e:
            return False, f"Shiferlashda xato: {str(e)}"
    
    def decrypt_disk(
        self,
        disk_path: str,
        password: str,
        progress_callback: Optional[Callable] = None
    ) -> Tuple[bool, str]:
        """
        Decrypt entire disk partition
        
        Args:
            disk_path: Disk path
            password: Decryption password
            progress_callback: Optional callback(percent, message)
        
        Returns:
            (success, message)
        """
        try:
            if not os.path.exists(disk_path):
                return False, f"Disk topilmadi: {disk_path}"
            
            # Xavfsizlik tekshiruvlari
            security_ok, security_msg = self.check_security(disk_path, password)
            if not security_ok:
                return False, security_msg
            
            # Temporary: bu dastur uchun o'qish huquqi berish
            self._grant_temp_access(disk_path)
            
            # Read salt file
            salt_file = os.path.join(disk_path, self.SALT_FILE)
            if not os.path.exists(salt_file):
                return False, "Disk shiferlangan emas yoki salt fayli topilmadi!"
            
            with open(salt_file, 'rb') as f:
                salt = f.read()
            
            # Derive key
            key = self._derive_key(password, salt)
            cipher = Fernet(key)
            
            if progress_callback:
                progress_callback(5, "Kalit tasdiqlandi...")
            
            # Get all encrypted files
            encrypted_files = []
            for root, dirs, files in os.walk(disk_path):
                for file in files:
                    if file.endswith(self.ENCRYPTED_EXT):
                        file_path = os.path.join(root, file)
                        encrypted_files.append(file_path)
            
            total_files = len(encrypted_files)
            if total_files == 0:
                return False, "Shiferlangan fayllar topilmadi!"
            
            if progress_callback:
                progress_callback(10, f"Topildi: {total_files} ta shiferlangan fayl...")
            
            # Decrypt each file
            decrypted_count = 0
            for idx, encrypted_path in enumerate(encrypted_files):
                try:
                    # Read encrypted file
                    with open(encrypted_path, 'rb') as f:
                        encrypted_data = f.read()
                    
                    # Decrypt
                    try:
                        data = cipher.decrypt(encrypted_data)
                    except:
                        # Wrong password - increment failed attempts
                        can_continue, attempts = self.increment_failed_attempts(disk_path)
                        metadata = self.load_security_metadata(disk_path)
                        max_attempts = metadata.get("max_attempts", 3) if metadata else 3
                        remaining = max_attempts - attempts
                        
                        if not can_continue:
                            return False, f"⛔ MAKSIMAL URINISHLAR OSHDI!\n\nXavfsizlik uchun disk bloklandi va ma'lumotlar o'chirildi!\n\nUrinishlar: {attempts}/{max_attempts}"
                        else:
                            return False, f"❌ Noto'g'ri parol!\n\n⚠️ Ogohlantirish: {remaining} ta urinish qoldi!\nKeyingi urinishda disk o'chiriladi!"
                    
                    # Write decrypted file
                    original_path = encrypted_path[:-len(self.ENCRYPTED_EXT)]
                    with open(original_path, 'wb') as f:
                        f.write(data)
                    
                    # Ochilgan faylni ko'rinadigan qilish
                    self._unhide_file(original_path)
                    
                    # Remove encrypted file
                    os.remove(encrypted_path)
                    
                    decrypted_count += 1
                    percent = 10 + int((idx / total_files) * 85)
                    
                    if progress_callback and idx % 10 == 0:
                        progress_callback(percent, f"Ochildi: {decrypted_count}/{total_files}")
                
                except Exception as e:
                    print(f"Fayl ochilmadi: {encrypted_path} - {str(e)}")
            
            # Remove salt file
            os.remove(salt_file)
            
            # Remove security file
            security_file = os.path.join(disk_path, self.SECURITY_FILE)
            if os.path.exists(security_file):
                os.remove(security_file)
            
            # Diskni qayta yozish mumkin qilish
            self._make_disk_writable(disk_path)
            
            if progress_callback:
                progress_callback(100, f"Tugallandi! {decrypted_count} ta fayl ochildi")
            
            # Reset failed attempts (muvaffaqiyatli decrypt)
            self.reset_failed_attempts(disk_path)
            
            return True, f"Disk muvaffaqiyatli ochildi!\n{decrypted_count} ta fayl ochildi."
        
        except Exception as e:
            return False, f"Ochishda xato: {str(e)}"
