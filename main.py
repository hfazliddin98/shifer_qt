"""
Disk Encryption System - Full Disk Encryption
Encrypts entire disk partitions with all files and folders
"""
import sys
import os
import subprocess
from pathlib import Path
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QProgressBar, QTextEdit, QFileDialog,
    QLineEdit, QInputDialog, QMessageBox, QSpinBox, QGroupBox, QListWidget, QDialog, QCheckBox
)
from PyQt6.QtCore import QThread, pyqtSignal, Qt
from PyQt6.QtGui import QFont, QIcon
from crypto_container import DiskEncryption


class SecurityDialog(QDialog):
    """Xavfsizlik sozlamalari dialog - Sodda va aniq"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.crypto = DiskEncryption()
        self.setWindowTitle("🛡️ Xavfsizlik Sozlamalari")
        self.setModal(True)
        self.setMinimumSize(750, 500)
        self.resize(800, 650)  # Default o'lcham
        
        # Sodda va aniq stil
        self.setStyleSheet("""
            QDialog {
                background-color: #f5f5f5;
                font-size: 12pt;
            }
            QGroupBox {
                background-color: white;
                border: 1px solid #ccc;
                border-radius: 5px;
                margin-top: 20px;
                padding: 20px;
                font-size: 13pt;
                font-weight: bold;
                color: #333;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 10px;
            }
            QCheckBox {
                font-size: 12pt;
                padding: 5px;
                color: #333;
            }
            QCheckBox::indicator {
                width: 24px;
                height: 24px;
            }
            QLabel {
                font-size: 12pt;
                color: #555;
            }
            QSpinBox {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 3px;
                font-size: 12pt;
                min-width: 100px;
            }
        """)
        
        # Scroll area yaratish
        from PyQt6.QtWidgets import QScrollArea
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #f5f5f5;
            }
        """)
        
        # Content widget
        content_widget = QWidget()
        layout = QVBoxLayout(content_widget)
        layout.setSpacing(20)
        layout.setContentsMargins(25, 25, 25, 25)
        
        # Header - oddiy
        title = QLabel("🛡️ Disk Xavfsizlik Himoyasi")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title.setFont(title_font)
        title.setStyleSheet("color: #2c3e50; padding: 10px;")
        layout.addWidget(title)
        
        subtitle = QLabel("Diskingizni qo'shimcha himoya qatlamlari bilan xavfsizlashtiring")
        subtitle.setStyleSheet("color: #7f8c8d; font-size: 11pt; padding-left: 10px; margin-bottom: 10px;")
        layout.addWidget(subtitle)
        
        # 1. Noto'g'ri parol himoyasi
        self.password_protection_group = QGroupBox("🚫 Noto'g'ri Parol Himoyasi")
        password_layout = QVBoxLayout()
        password_layout.setSpacing(10)
        
        self.enable_password_limit = QCheckBox("Noto'g'ri parol limitini yoqish")
        self.enable_password_limit.setChecked(True)
        self.enable_password_limit.stateChanged.connect(self.toggle_password_limit)
        password_layout.addWidget(self.enable_password_limit)
        
        limit_layout = QHBoxLayout()
        limit_layout.addWidget(QLabel("Maksimal urinishlar:"))
        self.max_attempts = QSpinBox()
        self.max_attempts.setMinimum(1)
        self.max_attempts.setMaximum(10)
        self.max_attempts.setValue(3)
        limit_layout.addWidget(self.max_attempts)
        limit_layout.addStretch()
        password_layout.addLayout(limit_layout)
        
        self.password_protection_group.setLayout(password_layout)
        layout.addWidget(self.password_protection_group)
        
        # 2. Hardware binding
        self.hardware_group = QGroupBox("🖥️ Qurilmaga Bog'lash (Hardware Binding)")
        hardware_layout = QVBoxLayout()
        hardware_layout.setSpacing(10)
        
        self.enable_hardware_binding = QCheckBox("Faqat shu qurilmada ochilsin")
        self.enable_hardware_binding.setChecked(False)
        self.enable_hardware_binding.stateChanged.connect(self.toggle_hardware_info)
        hardware_layout.addWidget(self.enable_hardware_binding)
        
        # Qurilma ma'lumotlari - scroll bilan
        from PyQt6.QtWidgets import QScrollArea
        
        self.hardware_info_scroll = QScrollArea()
        self.hardware_info_scroll.setWidgetResizable(True)
        self.hardware_info_scroll.setMaximumHeight(150)
        self.hardware_info_scroll.setStyleSheet("""
            QScrollArea {
                background-color: #e8f4f8;
                border: 2px solid #3498db;
                border-radius: 5px;
            }
        """)
        self.hardware_info_scroll.setVisible(False)
        
        self.hardware_info_widget = QWidget()
        self.hardware_info_widget.setStyleSheet("""
            background-color: #e8f4f8;
            border: none;
            padding: 15px;
        """)
        
        hw_info_layout = QVBoxLayout(self.hardware_info_widget)
        hw_info_layout.setSpacing(8)
        
        info_title = QLabel("📊 Bu Qurilma Ma'lumotlari:")
        info_title.setStyleSheet("font-weight: bold; font-size: 13pt; color: #2980b9; margin-bottom: 5px;")
        hw_info_layout.addWidget(info_title)
        
        # Kompyuter nomi
        import platform
        computer_name = platform.node()
        name_label = QLabel(f"💻 Kompyuter nomi: <b>{computer_name}</b>")
        name_label.setStyleSheet("font-size: 11pt; color: #34495e; padding: 3px;")
        hw_info_layout.addWidget(name_label)
        
        # Platform
        system_info = f"{platform.system()} {platform.release()}"
        platform_label = QLabel(f"💿 Sistema: <b>{system_info}</b>")
        platform_label.setStyleSheet("font-size: 11pt; color: #34495e; padding: 3px;")
        hw_info_layout.addWidget(platform_label)
        
        # Processor
        processor = platform.processor() or platform.machine()
        if len(processor) > 50:
            processor = processor[:50] + "..."
        proc_label = QLabel(f"⚙️ Protsessor: <b>{processor}</b>")
        proc_label.setStyleSheet("font-size: 11pt; color: #34495e; padding: 3px;")
        hw_info_layout.addWidget(proc_label)
        
        # Hardware ID
        hw_id = self.crypto.get_hardware_id()[:20] + "..."
        hw_id_label = QLabel(f"🔑 Qurilma ID: <code style='background: white; padding: 2px 5px;'>{hw_id}</code>")
        hw_id_label.setStyleSheet("font-size: 10pt; color: #7f8c8d; padding: 3px;")
        hw_id_label.setWordWrap(True)
        hw_info_layout.addWidget(hw_id_label)
        
        self.hardware_info_scroll.setWidget(self.hardware_info_widget)
        hardware_layout.addWidget(self.hardware_info_scroll)
        
        self.hardware_group.setLayout(hardware_layout)
        layout.addWidget(self.hardware_group)
        
        # 3. Time-based expiry
        self.expiry_group = QGroupBox("⏰ Vaqt Cheklash (Auto-Destruct)")
        expiry_layout = QVBoxLayout()
        expiry_layout.setSpacing(10)
        
        self.enable_expiry = QCheckBox("Muddatli disk yaratish")
        self.enable_expiry.setChecked(False)
        self.enable_expiry.stateChanged.connect(self.toggle_expiry)
        expiry_layout.addWidget(self.enable_expiry)
        
        days_layout = QHBoxLayout()
        days_layout.addWidget(QLabel("Muddati:"))
        self.expiry_days = QSpinBox()
        self.expiry_days.setMinimum(1)
        self.expiry_days.setMaximum(365)
        self.expiry_days.setValue(30)
        self.expiry_days.setEnabled(False)
        days_layout.addWidget(self.expiry_days)
        days_layout.addWidget(QLabel("kun"))
        days_layout.addStretch()
        expiry_layout.addLayout(days_layout)
        
        self.expiry_group.setLayout(expiry_layout)
        layout.addWidget(self.expiry_group)
        
        layout.addStretch()
        
        # Tugmalar - katta va aniq
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)
        layout.addSpacing(15)
        
        ok_btn = QPushButton("✅ SAQLASH VA DAVOM ETISH")
        ok_btn.clicked.connect(self.accept)
        ok_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                font-weight: bold;
                font-size: 13pt;
                padding: 15px 30px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
        """)
        ok_btn.setMinimumHeight(55)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QPushButton("❌ BEKOR QILISH")
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #95a5a6;
                color: white;
                font-weight: bold;
                font-size: 13pt;
                padding: 15px 30px;
                border: none;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #7f8c8d;
            }
        """)
        cancel_btn.setMinimumHeight(55)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
        
        scroll.setWidget(content_widget)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
    
    def toggle_password_limit(self):
        self.max_attempts.setEnabled(self.enable_password_limit.isChecked())
    
    def toggle_hardware_info(self):
        """Qurilma ma'lumotlarini ko'rsatish/yashirish"""
        self.hardware_info_scroll.setVisible(self.enable_hardware_binding.isChecked())
    
    def toggle_expiry(self):
        self.expiry_days.setEnabled(self.enable_expiry.isChecked())
    
    def get_settings(self):
        """Sozlamalarni qaytarish"""
        return {
            "max_attempts": self.max_attempts.value() if self.enable_password_limit.isChecked() else None,
            "enable_hardware_binding": self.enable_hardware_binding.isChecked(),
            "expiry_days": self.expiry_days.value() if self.enable_expiry.isChecked() else None
        }


class PasswordDialog(QDialog):
    """Custom password input dialog with show/hide toggle"""
    
    def __init__(self, title, prompt, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setModal(True)
        self.setMinimumWidth(400)
        
        layout = QVBoxLayout(self)
        
        # Prompt label
        label = QLabel(prompt)
        layout.addWidget(label)
        
        # Password input with show/hide button
        password_layout = QHBoxLayout()
        
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setMinimumHeight(30)
        password_layout.addWidget(self.password_input)
        
        # Show/Hide button
        self.toggle_btn = QPushButton("👁")
        self.toggle_btn.setFixedSize(40, 30)
        self.toggle_btn.setCheckable(True)
        self.toggle_btn.setStyleSheet("""
            QPushButton {
                background-color: #f0f0f0;
                border: 1px solid #ccc;
                border-radius: 3px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #e0e0e0;
            }
            QPushButton:checked {
                background-color: #d0d0d0;
            }
        """)
        self.toggle_btn.clicked.connect(self.toggle_password_visibility)
        password_layout.addWidget(self.toggle_btn)
        
        layout.addLayout(password_layout)
        
        # Buttons
        button_layout = QHBoxLayout()
        
        ok_btn = QPushButton("OK")
        ok_btn.clicked.connect(self.accept)
        ok_btn.setDefault(True)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QPushButton("Bekor qilish")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)
    
    def toggle_password_visibility(self):
        if self.toggle_btn.isChecked():
            self.password_input.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_btn.setText("🙈")
        else:
            self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_btn.setText("👁")
    
    def get_password(self):
        return self.password_input.text()


class DiskWorker(QThread):
    """Background worker for disk encryption operations"""
    progress = pyqtSignal(int, str)
    finished = pyqtSignal(bool, str)
    
    def __init__(self, operation, disk_path, password):
        super().__init__()
        self.operation = operation
        self.disk_path = disk_path
        self.password = password
        self.crypto = DiskEncryption()
    
    def run(self):
        try:
            if self.operation == "encrypt":
                self.progress.emit(0, f"Disk shiferlash boshlandi: {self.disk_path}")
                success, msg = self.crypto.encrypt_disk(
                    self.disk_path,
                    self.password,
                    self.progress_callback
                )
                self.finished.emit(success, msg)
                
            elif self.operation == "decrypt":
                self.progress.emit(0, f"Disk shiferini ochish boshlandi: {self.disk_path}")
                success, msg = self.crypto.decrypt_disk(
                    self.disk_path,
                    self.password,
                    self.progress_callback
                )
                self.finished.emit(success, msg)
                
        except Exception as e:
            self.finished.emit(False, f"Xato: {str(e)}")
    
    def progress_callback(self, percent, message):
        self.progress.emit(percent, message)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.worker = None
        self.crypto = DiskEncryption()
        self.init_ui()
        
        # Responsive sozlamalar - ekran o'lchamiga moslash
        screen = QApplication.primaryScreen().availableGeometry()
        screen_width = screen.width()
        screen_height = screen.height()
        
        # Ekranning 85% ini egallash
        window_width = min(int(screen_width * 0.85), 1200)  # Max 1200px
        window_height = min(int(screen_height * 0.85), 850)  # Max 850px
        
        # Oynani o'rnatish va markazlash
        self.resize(window_width, window_height)
        self.setMinimumSize(900, 700)
        # Maximum size ni olib tashlash - katta qilish tugmasi ishlashi uchun
        
        # Oynani ekran markaziga qo'yish
        center_x = (screen_width - window_width) // 2
        center_y = (screen_height - window_height) // 2
        self.move(screen.x() + center_x, screen.y() + center_y)
    
    def keyPressEvent(self, event):
        """F11 tugmasi bilan full screen toggle"""
        if event.key() == Qt.Key.Key_F11:
            if self.isFullScreen():
                self.showNormal()
            else:
                self.showFullScreen()
        else:
            super().keyPressEvent(event)
    
    def keyPressEvent(self, event):
        """F11 tugmasi bilan full screen toggle"""
        if event.key() == Qt.Key.Key_F11:
            if self.isFullScreen():
                self.showNormal()
            else:
                self.showFullScreen()
        else:
            super().keyPressEvent(event)
    
    def init_ui(self):
        self.setWindowTitle("🔒 Disk Shiferlash Tizimi")
        
        # Professional va minimal stil
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f7fa;
            }
            QGroupBox {
                background-color: white;
                border: 1px solid #e4e7eb;
                border-radius: 8px;
                margin-top: 10px;
                padding: 15px 15px 20px 15px;
                font-weight: bold;
                font-size: 12pt;
                color: #1f2937;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 12px;
                top: 8px;
                padding: 0 8px;
                background-color: white;
            }
            QPushButton {
                border: none;
                border-radius: 6px;
                font-weight: 600;
                font-size: 11pt;
                padding: 12px 20px;
            }
            QPushButton:hover {
                opacity: 0.9;
            }
            QListWidget {
                background-color: #fafbfc;
                border: 1px solid #e4e7eb;
                border-radius: 6px;
                padding: 8px;
                font-size: 10pt;
            }
            QListWidget::item {
                padding: 10px;
                border-radius: 4px;
                margin: 2px 0;
                border: none;
            }
            QListWidget::item:selected {
                background-color: #eff6ff;
                color: #1e40af;
            }
            QListWidget::item:hover:!selected {
                background-color: #f9fafb;
            }
            QTextEdit {
                background-color: #fafbfc;
                border: 1px solid #e4e7eb;
                border-radius: 6px;
                padding: 8px;
                font-family: 'Consolas', monospace;
                font-size: 9pt;
                color: #374151;
            }
            QProgressBar {
                border: 1px solid #e4e7eb;
                border-radius: 6px;
                background-color: #f9fafb;
                height: 24px;
                text-align: center;
                font-size: 10pt;
                font-weight: 600;
            }
            QProgressBar::chunk {
                background-color: #3b82f6;
                border-radius: 5px;
            }
        """)
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QVBoxLayout(main_widget)
        layout.setSpacing(12)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Zamonaviy header
        header = QWidget()
        header.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                stop:0 #4f46e5, stop:1 #7c3aed);
            border-radius: 8px;
        """)
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 15, 20, 15)
        header_layout.setSpacing(5)
        
        title = QLabel("🔒 Disk Shiferlash Tizimi")
        title.setStyleSheet("color: white; font-size: 16pt; font-weight: bold;")
        header_layout.addWidget(title)
        
        subtitle = QLabel("Xavfsiz shiferlash • Hardware himoya • Vaqt cheklash")
        subtitle.setStyleSheet("color: rgba(255,255,255,0.9); font-size: 9pt;")
        header_layout.addWidget(subtitle)
        
        layout.addWidget(header)
        
        # Disk list - ixcham
        disk_group = QGroupBox()
        disk_layout = QVBoxLayout()
        disk_layout.setSpacing(8)
        disk_layout.setContentsMargins(5, 15, 5, 5)
        
        # Header with title and refresh button
        header_layout = QHBoxLayout()
        
        title_label = QLabel("💾 Mavjud Disklar")
        title_label.setStyleSheet("font-weight: bold; font-size: 12pt; color: #1f2937;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        refresh_btn = QPushButton("🔄 Yangilash")
        refresh_btn.clicked.connect(self.refresh_disks)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #ffffff;
                color: #374151;
                border: 1px solid #d1d5db;
                border-radius: 6px;
                font-size: 10pt;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background-color: #3b82f6;
                color: white;
                border: 1px solid #3b82f6;
            }
        """)
        refresh_btn.setFixedHeight(32)
        header_layout.addWidget(refresh_btn)
        disk_layout.addLayout(header_layout)
        
        # Separator line
        separator = QWidget()
        separator.setFixedHeight(1)
        separator.setStyleSheet("background-color: #e5e7eb;")
        disk_layout.addWidget(separator)
        
        disk_layout.addSpacing(8)
        
        self.disk_list = QListWidget()
        self.disk_list.setMinimumHeight(180)
        self.disk_list.setMaximumHeight(280)
        self.disk_list.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        disk_layout.addWidget(self.disk_list)
        
        disk_group.setLayout(disk_layout)
        layout.addWidget(disk_group)
        
        # Control buttons - kompakt
        control_group = QGroupBox("⚡ Boshqaruv")
        control_layout = QHBoxLayout()
        control_layout.setSpacing(10)
        control_layout.setContentsMargins(5, 20, 5, 5)
        
        self.encrypt_btn = QPushButton("🔒 Shiferlash")
        self.encrypt_btn.clicked.connect(self.encrypt_disk)
        self.encrypt_btn.setStyleSheet("""
            QPushButton {
                background-color: #ef4444;
                color: white;
            }
            QPushButton:hover {
                background-color: #dc2626;
            }
            QPushButton:disabled {
                background-color: #d1d5db;
                color: #9ca3af;
            }
        """)
        self.encrypt_btn.setFixedHeight(45)
        control_layout.addWidget(self.encrypt_btn)
        
        self.decrypt_btn = QPushButton("🔓 Ochish")
        self.decrypt_btn.clicked.connect(self.decrypt_disk)
        self.decrypt_btn.setStyleSheet("""
            QPushButton {
                background-color: #10b981;
                color: white;
            }
            QPushButton:hover {
                background-color: #059669;
            }
            QPushButton:disabled {
                background-color: #d1d5db;
                color: #9ca3af;
            }
        """)
        self.decrypt_btn.setFixedHeight(45)
        control_layout.addWidget(self.decrypt_btn)
        
        control_group.setLayout(control_layout)
        layout.addWidget(control_group)
        
        # Progress - ixcham
        progress_widget = QWidget()
        progress_widget.setStyleSheet("background-color: white; border-radius: 8px;")
        progress_layout = QVBoxLayout(progress_widget)
        progress_layout.setContentsMargins(15, 12, 15, 12)
        progress_layout.setSpacing(8)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        progress_layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("✅ Tayyor")
        self.status_label.setStyleSheet("""
            font-size: 11pt;
            font-weight: 600;
            color: #10b981;
        """)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        progress_layout.addWidget(self.status_label)
        
        layout.addWidget(progress_widget)
        
        # Log - ixcham
        log_group = QGroupBox("📝 Jarayon Logi")
        log_layout = QVBoxLayout()
        log_layout.setSpacing(0)
        log_layout.setContentsMargins(5, 20, 5, 5)
        
        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setFixedHeight(100)
        log_layout.addWidget(self.log_text)
        
        log_group.setLayout(log_layout)
        layout.addWidget(log_group)
        
        # Load disks after UI is ready
        self.refresh_disks()
    
    def refresh_disks(self):
        """Refresh disk list"""
        self.disk_list.clear()
        disks = self.crypto.get_available_disks()
        
        for disk in disks:
            disk_info = f"{disk['name']} ({disk['filesystem']}) - {disk['size']} - {disk['usage']}"
            self.disk_list.addItem(disk_info)
        
        self.log(f"Topildi: {len(disks)} ta disk")
    
    def log(self, message):
        self.log_text.append(message)
    
    def encrypt_disk(self):
        """Encrypt selected disk"""
        selected_item = self.disk_list.currentItem()
        if not selected_item:
            QMessageBox.warning(self, "Xato", "Diskni tanlang!")
            return
        
        # Extract disk path from selection
        disk_text = selected_item.text()
        disk_path = disk_text.split()[0]
        
        # Confirm
        reply = QMessageBox.question(
            self,
            "Tasdiqlash",
            f"⚠️ DIQQAT!\n\n{disk_path} diskini shiferlashni xohlaysizmi?\n\n"
            f"Diskdagi BARCHA fayllar shiferlandadi!\n"
            f"Bu jarayon orqaga qaytarilmaydi!\n\n"
            f"Davom etasizmi?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply != QMessageBox.StandardButton.Yes:
            return
        
        # Get password
        dialog = PasswordDialog("Parol kiriting", "Disk uchun parol yarating:", self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        password = dialog.get_password()
        
        if not password:
            return
        
        # Confirm password
        dialog2 = PasswordDialog("Parolni tasdiqlang", "Parolni qayta kiriting:", self)
        if dialog2.exec() != QDialog.DialogCode.Accepted:
            return
        password2 = dialog2.get_password()
        
        if password != password2:
            QMessageBox.warning(self, "Xato", "Parollar mos kelmadi!")
            return
        
        # Get security settings
        security_dialog = SecurityDialog(self)
        if security_dialog.exec() != QDialog.DialogCode.Accepted:
            return
        security_settings = security_dialog.get_settings()
        
        # Apply security settings
        if security_settings["max_attempts"]:
            self.crypto.create_security_metadata(
                disk_path,
                max_attempts=security_settings["max_attempts"],
                enable_hardware_binding=security_settings["enable_hardware_binding"],
                expiry_days=security_settings["expiry_days"]
            )
            self.log(f"🛑️ Xavfsizlik sozlamalari qo'llandi")
        
        self.log(f"Disk shiferlash boshlandi: {disk_path}")
        
        self.encrypt_btn.setEnabled(False)
        self.decrypt_btn.setEnabled(False)
        
        self.worker = DiskWorker("encrypt", disk_path, password)
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_encrypt_finished)
        self.worker.start()
    
    def decrypt_disk(self):
        """Decrypt selected disk"""
        selected_item = self.disk_list.currentItem()
        if not selected_item:
            QMessageBox.warning(self, "Xato", "Diskni tanlang!")
            return
        
        # Extract disk path from selection
        disk_text = selected_item.text()
        disk_path = disk_text.split()[0]
        
        # Get password
        dialog = PasswordDialog("Parol kiriting", f"{disk_path} disk paroli:", self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        password = dialog.get_password()
        
        if not password:
            return
        
        self.log(f"Disk shiferini ochish boshlandi: {disk_path}")
        
        self.encrypt_btn.setEnabled(False)
        self.decrypt_btn.setEnabled(False)
        
        self.worker = DiskWorker("decrypt", disk_path, password)
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_decrypt_finished)
        self.worker.start()
    
    def on_progress(self, percent, message):
        self.progress_bar.setValue(percent)
        self.status_label.setText(message)
        if message:
            self.log(f"{percent}% - {message}")
    
    def on_encrypt_finished(self, success, message):
        self.log(message)
        if success:
            QMessageBox.information(self, "Muvaffaqiyat", message)
        else:
            QMessageBox.critical(self, "Xato", message)
        
        self.encrypt_btn.setEnabled(True)
        self.decrypt_btn.setEnabled(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("Tayyor")
    
    def on_decrypt_finished(self, success, message):
        self.log(message)
        if success:
            QMessageBox.information(self, "Muvaffaqiyat", message)
        else:
            QMessageBox.critical(self, "Xato", message)
        
        self.encrypt_btn.setEnabled(True)
        self.decrypt_btn.setEnabled(True)
        self.progress_bar.setValue(0)
        self.status_label.setText("Tayyor")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
