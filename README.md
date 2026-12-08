# BLM101 - Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü

Bu proje, Bursa Teknik Üniversitesi Bilgisayar Mühendisliği Bölümü **BLM101 Bilgisayar Mühendisliğine Giriş** dersi dönem projesi kapsamında hazırlanmıştır.

---

## Öğrenci Bilgileri
* **Ad Soyad:** Ahmed Aşir Karataş
* **Öğrenci Numarası:** 26360859008

---

## Proje Konusu
**4. Grup:** Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü *(Mini CPU Akümülatör Simülatörü)*

---

## Kurulum ve Çalıştırma
Bu projenin çalışması için bilgisayarınızda **Python 3** (Python 3.8 veya üzeri önerilir) kurulu olması yeterlidir. Ekstra bir kütüphane kurulumu gerekmez.

1. Repoyu bilgisayarınıza indirin veya klonlayın:
   ```bash
   git clone https://github.com/Asirrkaratas/BLM101_26360859008_AhmedA-irKarata-.git
   ```
2. Proje klasörüne girin ve simülatörü çalıştırın:
   ```bash
   python src/cpu_simulator.py
   ```

---

## Proje ve Algoritma Açıklaması

### Genel Mimari
Program, tek yazmaçlı (Akümülatör tabanlı) bir işlemcinin temel çalışma döngüsü olan **Fetch – Decode – Execute** (Komutu Getir – Komutu Çöz – Komutu Yürüt) adımlarını simüle eder.

CPU simülasyonunda üç temel yazmaç (register) modellenmiştir:
* **`PC` (Program Counter / Program Sayacı):** Bellekte sıradaki çalıştırılacak komutun indeksini (adresini) tutar.
* **`IR` (Instruction Register / Komut Yazmacı):** Bellekten getirilen ve o an işlenen komutu tutar.
* **`ACC` (Accumulator / Akümülatör):** Aritmetik işlemlerin sonucunu tutan ana veri yazmacıdır.

### Desteklenen Komutlar
* `LOAD X`: Akümülatöre (`ACC`) `X` tam sayısını yükler.
* `ADD X`: `ACC` değerine `X` sayısını ekler.
* `SUB X`: `ACC` değerinden `X` sayısını çıkarır.
* `MUL X`: `ACC` değerini `X` ile çarpar.
* `HALT`: Programı ve makine döngüsünü sonlandırır.

### Fonksiyonların Görevleri (`src/cpu_simulator.py`)
* **`komutlari_al()`:** Kullanıcıdan `HALT` komutu girilene kadar sırayla komutları alır, sözdizimi ve tam sayı kontrolü yaparak `memory` listesinde saklar.
* **`fetch(memory, PC)`:** `memory[PC]` konumundaki komutu `IR` değişkenine alır ve bir sonraki adım için `PC` değerini `1` artırır.
* **`decode(IR)`:** `IR` içindeki komut metnini `.split()` ile ayırarak işlem adını (`opcode`) ve sayısal değerini (`operand`) döndürür.
* **`execute(opcode, operand, ACC)`:** Çözülen komuta göre `ACC` üzerinde işlemi gerçekleştirir. `HALT` komutu geldiğinde döngünün durması için `False` döndürür.
* **`cpu_calistir(memory)`:** `PC = 0` ve `ACC = 0` ile başlayarak `while PC < len(memory):` döngüsü içinde her adımda `fetch`, `decode` ve `execute` fonksiyonlarını sırayla çağırır ve güncel `PC` ile `Akümülatör` durumunu ekrana yazdırır.

### Örnek Kullanım ve Çıktı
```text
--- Mini CPU Akümülatör Simülatörü ---
Komutları girin (Bitirmek için HALT):
> LOAD 10
> ADD 5
> SUB 3
> HALT

--- Simülasyon Başlıyor ---
[LOAD 10] -> PC: 1 | Akümülatör: 10
[ADD 5] -> PC: 2 | Akümülatör: 15
[SUB 3] -> PC: 3 | Akümülatör: 12
[HALT] -> PC: 4 | Akümülatör: 12
Program sonlandırıldı.
```
