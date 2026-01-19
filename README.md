# 🔒 Disk Encryptor - Xavfsiz Shifrlash Tizimi

AES-256 shifrlash algoritmi yordamida fayllar va papkalarni shifrlash va deshifrlash dasturi.

## ✨ Imkoniyatlar

- 🔐 **AES-256 shifrlash** - eng xavfsiz shifrlash standarti
- 📁 **Bitta fayl yoki butun papkani shifrlash**
- 🔓 **Oson deshifrlash** - to'g'ri parol bilan
- ⚡ **TEZ KIRISH REJIMI** - shifrlangan faylni zudlik bilan ko'rish/tahrirlash- 📦 **VIRTUAL DISK** - bir marta parol, keyin barcha fayllar ochiq!- 🎨 **Zamonaviy Qt interfeysi** - qulay va tushunarli
- 📊 **Jarayon ko'rsatkichi** - real vaqtda progress
- 💾 **Disk/USB shifrlash** - butun diskni shifrlash
- 🧹 **Avtomatik tozalash** - vaqtinchalik fayllar avtomatik o'chadi
- � **Barcha fayl sistemalari** - NTFS, FAT32, exFAT, ext4 va boshqalar
- 🖥️ **Cross-platform** - Windows, Linux, macOS
- �🇺🇿 **O'zbek tilida** - interfeys va xabarlar

## 📋 O'rnatish

### 1. Python o'rnatilganligini tekshiring
```bash
python --version
```
(Python 3.8 yoki yuqori versiya kerak)

### 2. Kutubxonalarni o'rnating
```bash
pip install -r requirements.txt
```

## 🚀 Ishga tushirish

```bash
python main.py
```

## 📖 Foydalanish

### Faylni shifrlash:
1. "Shifrlash (Encrypt)" tugmasini tanlang
2. "Bitta fayl" tugmasini bosing
3. "Ko'rish..." orqali faylni tanlang
4. Kuchli parolni kiriting (kamida 6 belgi)
5. "Boshlash" tugmasini bosing
6. Shifrlangan fayl `.encrypted` kengaytmasi bilan saqlanadi

### Papkani shifrlash:
1. "Shifrlash (Encrypt)" tugmasini tanlang
2. "Butun papka" tugmasini bosing
3. Papkani tanlang
4. Parolni kiriting
5. "Boshlash" tugmasini bosing
6. Papkadagi barcha fayllar shifrlangan bo'ladi

### Deshifrlash:
1. "Deshifrlash (Decrypt)" tugmasini tanlang
2. Shifrlangan fayl yoki papkani tanlang
3. Shifrlashda ishlatilgan parolni kiriting
4. "Boshlash" tugmasini bosing

### ⚡ Tez kirish rejimi (Quick Access):
**Shifrlangan faylni tez ko'rish/tahrirlash uchun:**

1. "Deshifrlash (Decrypt)" + "Bitta fayl" tanlang
2. ✅ "⚡ Tez kirish rejimi" belgisini qo'ying
3. Shifrlangan faylni tanlang
4. Parolni kiriting
5. "Boshlash" bosing
6. Fayl **avtomatik ochiladi** (Word, PDF, rasm va h.k.)
7. Ko'ring, tahrirlang, keyin yoping
8. O'zgarishlarni saqlamoqchi bo'lsangiz - boshqa joyga "Save As" qiling

**Tez kirish afzalliklari:**
- ⚡ **Sekundlar ichida** - to'liq deshifrlash kerak emas
- 📂 **Avtomatik ochish** - fayl dasturida ochiladi
- 🧹 **Avtomatik tozalash** - dastur yopilganda o'chadi
- 💾 **Xotira tejash** - asl fayl o'zgarmaydi

**Ogohlantirish:**
- Vaqtinchalik fayl `temp` papkada saqlanadi
- Dastur yopilganda avtomatik o'chiriladi
- O'zgarishlarni saqlash uchun boshqa joyga nusxalang!

### 📦 Virtual Disk (Bir marta parol - BitLocker o'xshash):
**Papkani virtual diskga aylantirish - bir marta parol kiritib, barcha fayllar ochiq!**

#### Virtual disk yaratish:
1. **"📦 Virtual Disk Yaratish"** tugmasini bosing
2. Papkani tanlang (masalan, "Mening Hujjatlar")
3. Virtual disk fayl nomini kiriting (masalan, `mydisk.vdisk`)
4. Kuchli parol kiriting va tasdiqlang
5. Kutib turing - virtual disk yaratilmoqda...
6. ✅ Tayyor! Virtual disk yaratildi

#### Virtual diskni ochish (Mount):
1. **"🔓 Virtual Disk Ochish"** tugmasini bosing
2. Virtual disk faylini tanlang (`.vdisk`)
3. **Parolni bir marta kiriting** 🔑
4. ✅ Disk ochildi!
5. Papka avtomatik ochiladi
6. **Barcha fayllar oddiy fayllar kabi** - parol kerak emas!
7. Ko'ring, tahrirlang, qo'shing - istalgancha ishlang

#### Virtual diskni yopish (Dismount):
1. **"🔒 Virtual Disk Yopish"** tugmasini bosing
2. Diskni tanlang
3. ✅ Disk yopildi va fayllar yana shifrlangan!

**Virtual disk afzalliklari:**
- 🔐 **Bir marta parol** - mount qilingandan keyin parol kerak emas
- 📂 **Oddiy disk kabi** - fayllar normal holatda
- ⚡ **Tez kirish** - barcha fayllar bir vaqtda
- 💾 **USB ga ko'chirish mumkin** - virtual disk bitta fayl
- 🔒 **Avtomatik himoya** - dismount qilganda yoki kompyuter o'chganda

**Qachon ishlatish:**
- ✅ Ko'p fayllar bilan ishlash
- ✅ Tez-tez ochish/tahrirlash
- ✅ BitLocker o'xshash funksiya kerak
- ✅ Qulay ishlash muhim

**Misol:**
```
1. "Mening Hujjatlar" papkasini virtual diskga aylantiring
   → mydisk.vdisk (1 ta fayl, 500 MB)

2. USB ga ko'chiring
   → USB/mydisk.vdisk

3. Boshqa kompyuterda ochish:
   → Parol bir marta → Barcha fayllar ochiq! ✅

4. Ishingiz tugadi:
   → Dismount → Fayllar yana shifrlangan! 🔒
```

## ⚠️ Muhim eslatmalar

- **Parolni unutmang!** Parol yo'qolsa, ma'lumotlarni qayta tiklash imkonsiz
- Parolni xavfsiz joyda saqlang
- **DIQQAT**: Muhim fayllarning **zaxira nusxasini** albatta oling!
- Kuchli parol ishlating (katta-kichik harflar, raqamlar, belgilar)
- **Disk format qilinsa** - shifrlangan fayllar ham o'chib, qayta tiklanmaydi!
- Bu dastur fayl-darajasida shifrlaydi (har bir fayl alohida)
- Disk-darajasida shifrlash emas (BitLocker kabi emas)

## 🔧 Texnik ma'lumotlar

### ⚠️ Shifrlash turi - MUHIM!
- **Tur**: Fayl-darajasida shifrlash (File-level encryption)
- Har bir fayl alohida shifrlanadi
- Fayl sistemasi o'zgartirilmaydi
- Disk strukturasi saqlanadi
- **Bu to'liq disk shifrlash EMAS** (BitLocker emas)

### 🔐 To'liq disk shifrlash kerakmi?
Agar **to'liq disk shifrlash** (Full Disk Encryption) kerak bo'lsa:
- ✅ **Windows Pro/Enterprise**: BitLocker ishlatishingiz kerak
- ✅ **Windows Home**: VeraCrypt (bepul) ishlatishingiz kerak
- 📖 Batafsil: [FULL_DISK_ENCRYPTION.md](FULL_DISK_ENCRYPTION.md) faylini o'qing

### Shifrlash algoritmi
- **Algoritm**: AES-256 (Fernet)
- **Kalit olish**: PBKDF2 + SHA-256
- **Iteratsiyalar**: 100,000
- **Salt**: 16 bayt (random)
- **Binary format**: Har qanday fayl sistemasida ishlaydi

### Fayl strukturasi
Shifrlangan fayllar quyidagi strukturaga ega:
```
[16 bayt salt][shifrlangan ma'lumotlar]
```

### 🌐 Qo'llab-quvvatlanadigan fayl sistemalari

| Fayl sistemasi | Windows | Linux | macOS | USB | Qo'llab-quvvatlash |
|----------------|---------|-------|-------|-----|-------------------|
| **NTFS** | ✅ | ✅ | ✅ | ✅ | To'liq |
| **FAT32** | ✅ | ✅ | ✅ | ✅ | To'liq |
| **exFAT** | ✅ | ✅ | ✅ | ✅ | To'liq |
| **ext4** | ❌ | ✅ | ✅ | ✅ | To'liq |
| **ext3/ext2** | ❌ | ✅ | ✅ | ✅ | To'liq |
| **HFS+** | ❌ | ❌ | ✅ | ✅ | To'liq |
| **APFS** | ❌ | ❌ | ✅ | ✅ | To'liq |
| **Btrfs** | ❌ | ✅ | ❌ | ✅ | To'liq |

**Muhim:** 
- Dastur binary ma'lumotlar bilan ishlaydi
- Fayl sistemasi turi muhim emas
- Shifrlangan fayllar har qanday tizimda ochiladi
- Cross-platform: Windows da shifrlangan → Linux da ochiladi ✅

### ⏱️ Deshifrlash vaqti (taxminiy)

#### Disk shifrlash (BitLocker):
- **Kirish vaqti**: Deyarlik 0 (parol kiritgandan keyin fayllar avtomatik ochiladi)
- **Ishlash**: Real-time deshifrlash (faylni ochganda avtomatik)
- **Kutish**: Yo'q, fayllar oddiy tezlikda ochiladi

#### ⚡ Tez kirish rejimi (Bu dastur):
- **Kirish vaqti**: 1-3 soniya (fayl hajmiga qarab)
- **Ishlash**: Faylni vaqtincha deshifrlaydi va ochadi
- **Foydalanish**: Ko'rish/tahrirlash uchun ideal
- **Vaqt**:
  - 📄 1 MB → ~0.5 soniya
  - 📄 10 MB → ~1-2 soniya
  - 📄 100 MB → ~5-10 soniya

#### Fayl shifrlash - To'liq de
[16 bayt salt][shifrlangan ma'lumotlar]
```

### ⚙️ Disk shifrlash vs Fayl shifrlash

| Xususiyat | Disk shifrlash (BitLocker) | Fayl shifrlash (Bu dastur) |
|-----------|---------------------------|---------------------------|
| Shifrlash darajasi | Butun disk | Har bir fayl |
| Format qilish | Ma'lumotlar yo'qoladi | Ma'lumotlar yo'qoladi |
| Fayl o'chirish | Shifrlash saqlanadi | Fayl butunlay yo'qoladi |
| Shifrlash tezligi | Tezroq (bir marta) | Sekinroq (har fayl) |
| **Deshifrlash tezligi** | **Real-time** (fonda) | **To'liq qayta ishlash** |
| Moslashuvchanlik | Past | Yuqori (tanlab) |
| Faylga kirish | Avtomatik ochiladi | Avval deshifrlash kerak |

### ⏱️ Deshifrlash vaqti (taxminiy)

#### Disk shifrlash (BitLocker):
- **Kirish vaqti**: Deyarlik 0 (parol kiritgandan keyin fayllar avtomatik ochiladi)
- **Ishlash**: Real-time deshifrlash (faylni ochganda avtomatik)
- **Kutish**: Yo'q, fayllar oddiy tezlikda ochiladi

#### Fayl shifrlash (Bu dastur):
- **Deshifrlash jarayoni**: Har bir fayl to'liq qayta ishlanadi
- **Vaqt har bir fayl uchun**:
  - 📄 10 MB fayl → ~1-2 soniya
  - 📄 100 MB fayl → ~5-10 soniya
  - 📄 1 GB fayl → ~30-60 soniya
  - 💾 10 GB disk → ~10-20 daqiqa
  - 💾 100 GB disk → ~2-3 soat
  - 💾 500 GB disk → ~8-12 soat

#### Misollar:

**Kichik loyiha (100 ta fayl, 500 MB):**
- Shifrlash: ~2-3 daqiqa
- Deshifrlash: ~2-3 daqiqa

**O'rtacha USB (1000 ta fayl, 8 GB):**
- Shifrlash: ~15-20 daqiqa
- Deshifrlash: ~15-20 daqiqa

**Katta disk (10,000 ta fayl, 100 GB):**
- Shifrlash: ~2-3 soat
- Deshifrlash: ~2-3 soat

⚠️ **Muhim**: 
- Fayl shifrlashda deshifrlash vaqti = shifrlash vaqti
- Disk hajmi qancha katta bo'lsa, shuncha uzoq vaqt ketadi
- Kompyuter tezligiga ham bog'liq (CPU, disk tezligi)

## 📁 Loyiha strukturasi

```
shifer_qt/
├── main.py                    # Asosiy dastur (Qt GUI)
├── crypto_engine.py           # Shifrlash mexanizmi
├── decrypt_standalone.py      # Mustaqil deshifrlash dasturi
├── decrypt_simple.py          # Oddiy deshifrlash skripti
├── requirements.txt           # Kutubxonalar ro'yxati
├── README.md                  # Qo'llanma
├── FULL_DISK_ENCRYPTION.md    # To'liq disk shifrlash haqida
└── BUILD_EXE.md              # EXE yaratish qo'llanmasi
```

## 🛠️ Koddan foydalanish

### Qt GUI dastur (to'liq funksiyalar):
```bash
python main.py
```

### Mustaqil deshifrlash (standalone):
```bash
python decrypt_standalone.py file.encrypted
```

### Oddiy deshifrlash (simple):
```bash
python decrypt_simple.py file.encrypted parol
```

### Python kodda:
```python
from crypto_engine import CryptoEngine

engine = CryptoEngine()

# Faylni shifrlash
engine.encrypt_file('document.txt', 'my_password')

# Faylni deshifrlash
engine.decrypt_file('document.txt.encrypted', 'my_password')

# Papkani shifrlash
success, total = engine.encrypt_folder('/path/to/folder', 'my_password')

# Papkani deshifrlash
success, total = engine.decrypt_folder('/path/to/folder', 'my_password')
```

## 🎁 Python kerak bo'lmagan versiya (EXE)

Shifrlangan fayllarni **Python o'rnatmasdan** ochish uchun:

### EXE yaratish:
```bash
pip install pyinstaller
pyinstaller --onefile --name "Decryptor" decrypt_standalone.py
```

### Natija:
```
dist/Decryptor.exe  (~10-15 MB)
```

### Foydalanish:
1. **Drag & Drop**: Shifrlangan faylni `Decryptor.exe` ga torting
2. **Kommanda qatori**: `Decryptor.exe file.encrypted`
3. **Interaktiv**: `Decryptor.exe` ni ishga tushiring

**Batafsil**: [BUILD_EXE.md](BUILD_EXE.md) faylini o'qing

## 🔒 Xavfsizlik

- Parollar xotirada saqlanmaydi
- Har safar yangi salt ishlatiladi
- PBKDF2 bilan parol kuchliroq qilinadi
- AES-256 - harbiy darajadagi shifrlash
- Binary format - fayl sistemasidan mustaqil
- Cross-platform - har qanday platformada ochiladi

### 🌍 Cross-platform ishlash

**Misol workflow:**
```
1. Windows da shifrlash (NTFS disk)
   → document.pdf → document.pdf.encrypted

2. USB ga ko'chirish (FAT32 format)
   → document.pdf.encrypted (ishlatiladi ✅)

3. Linux da ochish (ext4 disk)
   → document.pdf.encrypted + parol → document.pdf ✅

4. macOS da tahrirlash (APFS disk)
   → document.pdf ni tahrirlash → qayta shifrlash ✅
```

**Afzalliklar:**
- ✅ Fayl platformadan mustaqil
- ✅ USB orqali oson uzatish
- ✅ Har qanday OS da ochiladi
- ✅ Fayl sistemasi o'zgartirilmaydi

## ⚠️ Xavf holatlari (Ma'lumotlar yo'qoladi!)

1. **❌ Disk format qilish** - hamma fayllar butunlay o'chadi
2. **❌ Parolni unutish** - deshifrlash imkonsiz
3. **❌ Shifrlangan fayllarni o'chirish** - qayta tiklab bo'lmaydi
4. **❌ Disk buzilishi** - fizik shikast
5. **❌ Virus/Malware** - fayllarni buzishi mumkin

### 🛡️ Himoya choralari:

- ✅ **Zaxira nusxa** - muhim fayllarni boshqa joyda saqlang
- ✅ *⚡ Tez kirish rejimidan foydalaning** - bitta fayl uchun eng tez yo'l
2. **Kichik fayllarni shifrlang** - faqat muhim hujjatlar
3. **Butun diskni emas** - kerakli papkalarni tanlang  
4. **SSD disk tezroq** - HDD diskka qaraganda 2-3 barobar tez
5. **Katta fayllarni** - zip qilib, keyin shifrlang (tezroq)
6. **Bir necha bor test qiling** - kichik faylda sinab ko'ring

### 🎯 Qaysi rejimni tanlash kerak?

| Holat | Tavsiya |
|-------|---------|
| Faylni tez ko'rish/tahrirlash | ⚡ **Tez kirish rejimi** |
| Faylni butunlay qayta tiklash | 🔓 To'liq deshifrlash |
| Ko'p fayllar bilan ishlash | 🔓 Papka deshifrlash |
| Xavfsizroq (temp fayl yo'q) | 🔓 To'liq deshifrlash |
| Tezlik muhim | ⚡ **Tez kirish rejimi** |oat ajrating
- ✅ **Quvvat ta'minoti** - jarayon tugaguncha kompyuter o'chmasin

### 💡 Tavsiyalar vaqtni tejash uchun:

1. **Kichik fayllarni shifrlang** - faqat muhim hujjatlar
2. **Butun diskni emas** - kerakli papkalarni tanlang  
3. **SSD disk tezroq** - HDD diskka qaraganda 2-3 barobar tez
4. **Katta fayllarni** - zip qilib, keyin shifrlang (tezroq)
5. **Bir necha bor test qiling** - kichik faylda sinab ko'ring

## 📝 Litsenziya

Bu loyiha shaxsiy foydalanish uchun yaratilgan. O'zingizning mas'uliyatingiz ostida foydalaning.

## 🤝 Hissa qo'shish

Xatoliklarni topganda yoki yaxshilash takliflaringiz bo'lsa, issue oching!

## 📞 Yordam

Savollar bo'lsa, GitHub Issues orqali murojaat qiling.

---

**Diqqat**: Bu dasturni faqat qonuniy maqsadlarda ishlating. O'z fayllaringizni shifrlang!
