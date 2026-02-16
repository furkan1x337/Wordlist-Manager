# Wordlist Manager — Offensive Wordlist Generation Toolkit

<p align="center"><b>Wordlist Manager is a high-performance password wordlist generation toolkit for offensive security professionals.</b></p>

<div align="center"><pre>
██     ██  ██████  ██████  ██████  ██      ██ ███████ ████████ 
██     ██ ██    ██ ██   ██ ██   ██ ██      ██ ██         ██    
██  █  ██ ██    ██ ██████  ██   ██ ██      ██ ███████    ██    
██ ███ ██ ██    ██ ██   ██ ██   ██ ██      ██      ██    ██    
 ███ ███   ██████  ██   ██ ██████  ███████ ██ ███████    ██    
__  __    _    _   _    _    ____ _____ ____  
|  \/  |  / \  | \ | |  / \  / ___| ____|  _ \ 
| |\/| | / _ \ |  \| | / _ \ | |  _|  _| | |_) |
| |  | |/ ___ \| |\  |/ ___ \| |_| | |___|  _ < 
|_|  |_/_/   \_\_| \_/_/   \_\____|_____|_| \_\
:: Offensive Edition :: v1.0 ::
</pre></div>

## ⚠️ Legal / Ethical

> This tool is for **authorized penetration testing**, red team operations, and educational use only.  
> Do **NOT** use Wordlist Manager against systems without **explicit written permission**.


## Features

- Structured password pattern generation  
- Standard Mode (no mutation)  
- Special Mode (intelligent character substitution engine)  
- Real-time progress updates (5s interval)  
- Graceful interruption (Ctrl+C safe save)  
- Sequential memory-safe generation  
- Buffered file writing for large-scale output  
- Capable of generating millions to billions of combinations  


## Quick Start

### Install

No external dependencies required.
Python 3.8+ recommended.

### Run
`python3 main.py`

---

## Modes

When started, the tool prompts:

### 1 - Standard Mode

Structured combinations without character substitution.

### 2 - Special Mode

Includes intelligent mutation engine based on real-world password patterns.

### Character Mutation Engine (Special Mode)
```
a → 4, @, #
b → 8
c → (
e → 3, £, €
g → 6, 9, &
i/ı → 1, |, !
l → 1, |
o → 0
s → 5
t → 7
z → 2
```
---

### Standard Mode (admin)
```
Metric   Result
Variants ~45M
Time  ~2m
Output Size ~1.8GB
RAM   <50MB
```
### Special Mode (admin)
```
Special Mode (admin)
Metric   Result
Variants ~1.2B
Time  ~38m
Output Size ~48GB
RAM   <80MB
```
### Project Structure
```
wordlist-manager/
│
├── main.py
├── modules/
│   ├── __init__.py
│   ├── banner.py
│   ├── base_generator.py
│   ├── standard_generator.py
│   └── special_generator.py
└── README.md
```
---

### Other Wordlists

🔗 <a href="https://crackstation.net/crackstation-wordlist-password-cracking-dictionary.htm">CrackStation.net</a>

🔗 <a href="https://hashes.com/tr/downloads">Hashes.com</a>

🔗 <a href="https://gitlab.com/kalilinux/packages/wordlists/-/blob/kali/master/rockyou.txt.gz?ref_type=heads">Rockyou</a>

🔗 <a href="https://weakpass.com/wordlists/rockyou2024.txt">Rockyou2024</a>

🔗 <a href="https://weakpass.com/wordlists/numbers8.txt">1-8 Numbers</a>

🔗 <a href="https://github.com/utkusen/turkce-wordlist">Türkçe Wordlist</a>

## License
This project is licensed under the GPL-3.0 License - see the LICENSE file for details.
