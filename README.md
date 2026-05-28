<div align="center">

```
  ___  _  _ _____ ___ _  _   ___  ___  ___
 / _ \| \| |_   _| __| \| | | _ \| _ \/ _ \
| (_) | .` | | | | _|| .` | |  _/|   / (_) |
 \___/|_|\_| |_| |___|_|\_| |_|  |_|_\\___/
```

# iPhone APN Profile Creator — Iran Edition v2.0

[![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey?style=flat-square)]()
[![Telegram](https://img.shields.io/badge/Telegram-@mostalzem-blue?style=flat-square&logo=telegram)](https://t.me/mostalzem)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)]()

**A Python tool to generate custom `.mobileconfig` APN profiles for iPhone 14 & 15 in Iran**

[🇮🇷 Persian Guide](#-persian-guide) • [🇬🇧 English Guide](#-english-guide) • [📬 Contact](#-contact)

</div>

---

## 🇬🇧 English Guide

### What is this?

**Anten Pro** is a Python script that generates `.mobileconfig` cellular APN profiles for iPhones.
It supports all major Iranian operators: **MCI (Hamrah Avval)**, **MTN Irancell**, and **RighTel**.

### Requirements

- Python 3.x
- `colorama` library

### Installation

**Step 1 — Install Python**

Download from [python.org](https://python.org/downloads) and make sure to check **"Add Python to PATH"** during install.

**Step 2 — Install dependencies**

```bash
python -m pip install colorama
```

**Step 3 — Run the tool**

```bash
python anten_pro.py
```

### How to use

1. Run the script
2. Select your operator from the menu
3. Skip proxy settings (just press Enter) unless you have one
4. The `.mobileconfig` file will be created in the same folder

### Install profile on iPhone

1. Send the `.mobileconfig` file to your iPhone via **Telegram, Email, or AirDrop**
2. Tap the file → **Save to Files**
3. Go to **Settings → VPN & Device Management** → tap the profile → **Install**
4. Go to **Settings → Cellular** → enable **Data Roaming**
5. Set network to **5G or LTE**
6. **Restart** your iPhone

### Important Tips

| Tip | Details |
|-----|---------|
| 🗑️ Remove old profiles | Always delete old profiles before installing a new one |
| 📡 Best operator | MCI (Hamrah Avval) gives the best results |
| 🚫 One SIM only | Don't use two SIM cards at the same time |
| 🔄 Signal dropped? | Restart your iPhone |
| 🌙 Midnight issue | Switch to 2G after midnight, wait until morning |
| 🆔 New UUID | If the profile doesn't work, generate a new one |

---

## 🇮🇷 Persian Guide

### این ابزار چیست؟

**Anten Pro** یک اسکریپت پایتون است که فایل‌های `.mobileconfig` برای تنظیم APN سلولار آیفون می‌سازد.
از تمام اپراتورهای اصلی ایران پشتیبانی می‌کند: **همراه اول**، **ایرانسل** و **رایتل**.

### پیش‌نیازها

- Python 3.x
- کتابخانه `colorama`

### نصب و راه‌اندازی

**مرحله ۱ — نصب پایتون**

از سایت [python.org](https://python.org/downloads) دانلود کنید و حتماً تیک **"Add Python to PATH"** را بزنید.

**مرحله ۲ — نصب وابستگی‌ها**

```bash
python -m pip install colorama
```

**مرحله ۳ — اجرای برنامه**

```bash
python anten_pro.py
```

### نحوه استفاده

1. برنامه را اجرا کنید
2. اپراتور خود را از منو انتخاب کنید
3. تنظیمات پروکسی را خالی بگذارید (Enter بزنید)
4. فایل `.mobileconfig` در همان پوشه ساخته می‌شود

### نصب پروفایل روی آیفون

1. فایل `.mobileconfig` را از طریق **تلگرام، ایمیل یا AirDrop** به آیفون بفرستید
2. روی فایل بزنید → **Save to Files**
3. وارد **Settings → VPN & Device Management** شوید → پروفایل را انتخاب و **Install** کنید
4. وارد **Settings → Cellular** شوید → **Data Roaming** را فعال کنید
5. شبکه را روی **5G یا LTE** تنظیم کنید
6. گوشی را **ریستارت** کنید

### نکات مهم

| نکته | توضیح |
|------|-------|
| 🗑️ حذف پروفایل قدیمی | قبل از نصب پروفایل جدید، پروفایل قبلی را حذف کنید |
| 📡 بهترین اپراتور | همراه اول بهترین نتیجه را می‌دهد |
| 🚫 یک سیم‌کارت | از دو سیم‌کارت همزمان استفاده نکنید |
| 🔄 آنتن قطع شد؟ | گوشی را ریستارت کنید |
| 🌙 مشکل بعد از نیمه شب | شبکه را روی 2G بگذارید تا صبح برگردد |
| 🆔 UUID جدید | اگر پروفایل کار نکرد، یک UUID جدید بسازید |

---

## 📋 Operators & APN Settings

| Operator | APN Name | Auth Type | Protocol |
|----------|----------|-----------|----------|
| MCI | mcinet | PAP | IPv4+IPv6 |
| MCI | cmcom | PAP | IPv4+IPv6 |
| MTN Irancell | mtnirancell | PAP | IPv4+IPv6 |
| MTN Irancell | SYSTEC | PAP | IPv4+IPv6 |
| RighTel | Rightel | CHAP | IPv4+IPv6 |

---

## 📬 Contact

- **Developer:** pedram
- **Telegram:** [@mostalzem](https://t.me/mostalzem)

---

<div align="center">
Made with ❤️ by pedram &nbsp;|&nbsp; <a href="https://t.me/mostalzem">@mostalzem</a>
</div>
