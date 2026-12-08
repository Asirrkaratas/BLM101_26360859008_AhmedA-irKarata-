# BLM101 Bilgisayar Mühendisliğine Giriş - Proje
# Konu: Makine Döngüsü ve Akümülatör (Accumulator) CPU Simülatörü


def komutlari_al():
    """Kullanıcıdan sırayla CPU komutlarını alır ve bellek (memory) listesi olarak döndürür."""
    memory = []
    gecerli_komutlar = {"LOAD", "ADD", "SUB", "MUL"}

    print("--- Mini CPU Akümülatör Simülatörü ---")
    print("Komutları girin (Bitirmek için HALT):")

    while True:
        # Kullanıcıdan komutu alıp baş/son boşlukları temizler ve büyük harfe çeviririz
        girdi = input("> ").strip().upper()

        if not girdi:
            print("Uyarı: Boş komut girilemez, lütfen tekrar deneyin.")
            continue

        parcalar = girdi.split()
        opcode = parcalar[0]

        # HALT komutu tek başına girilmelidir
        if opcode == "HALT":
            if len(parcalar) != 1:
                print("Uyarı: HALT komutu yanına sayı almaz. Sadece 'HALT' yazın.")
                continue
            memory.append("HALT")
            break

        # Diğer komutlar (LOAD, ADD, SUB, MUL) yanına mutlaka bir tam sayı almalıdır
        if opcode in gecerli_komutlar:
            if len(parcalar) != 2:
                print(f"Uyarı: '{opcode}' komutu yanına bir sayı almalıdır (Örn: {opcode} 10).")
                continue
            try:
                int(parcalar[1])  # Sayının tam sayı olup olmadığını kontrol ederiz
            except ValueError:
                print("Uyarı: Komutun yanındaki değer bir tam sayı olmalıdır.")
                continue

            memory.append(f"{opcode} {parcalar[1]}")
        else:
            print(f"Uyarı: '{opcode}' tanınmayan bir komut! (LOAD, ADD, SUB, MUL veya HALT kullanın)")

    return memory


def fetch(memory, PC):
    """Fetch (Komutu Getir) aşaması: PC'nin gösterdiği adresteki komutu alır ve PC'yi 1 artırır."""
    # Program Sayacı (PC) indeksindeki komutu Komut Yazmacı'na (IR) yükleriz
    IR = memory[PC]
    # Bir sonraki komut için Program Sayacını 1 artırırız
    PC += 1
    return IR, PC


def decode(IR):
    """Decode (Komutu Çöz) aşaması: IR içindeki komutu işlem adı (opcode) ve sayı (operand) olarak ayırır."""
    parcalar = IR.split()
    opcode = parcalar[0]

    # HALT komutunda sayısal değer (operand) olmadığı için None döndürürüz
    if opcode == "HALT":
        return opcode, None

    operand = int(parcalar[1])
    return opcode, operand


def execute(opcode, operand, ACC):
    """Execute (Komutu Yürüt) aşaması: Çözülen komutu Akümülatör (ACC) üzerinde uygular."""
    # İşlem devam edecekse True, HALT geldiyse False döndürülür
    if opcode == "LOAD":
        ACC = operand
        return ACC, True
    elif opcode == "ADD":
        ACC += operand
        return ACC, True
    elif opcode == "SUB":
        ACC -= operand
        return ACC, True
    elif opcode == "MUL":
        ACC *= operand
        return ACC, True
    elif opcode == "HALT":
        return ACC, False

    return ACC, False


def cpu_calistir(memory):
    """Makine döngüsünü (Fetch -> Decode -> Execute) while döngüsü içinde adım adım çalıştırır."""
    # Başlangıçta Program Sayacı (PC) ve Akümülatör (ACC) sıfırlanır
    PC = 0
    ACC = 0
    calisiyor = True

    print("\n--- Simülasyon Başlıyor ---")

    # Bellek bitene kadar veya HALT komutu gelene kadar makine döngüsü devam eder
    while PC < len(memory):
        # 1. FETCH: Sıradaki komutu bellekten getir ve PC'yi güncelle
        IR, PC = fetch(memory, PC)

        # 2. DECODE: Komutu işlem (opcode) ve değer (operand) olarak çöz
        opcode, operand = decode(IR)

        # 3. EXECUTE: İşlemi Akümülatör üzerinde yürüt
        ACC, calisiyor = execute(opcode, operand, ACC)

        # Her adımın sonunda durum raporunu ekrana basarız
        print(f"[{IR}] -> PC: {PC} | Akümülatör: {ACC}")

        # HALT komutu çalıştırıldıysa döngüden çıkılır
        if not calisiyor:
            break

    print("Program sonlandırıldı.")


# Bu dosya doğrudan çalıştırıldığında simülatörü başlatır
if __name__ == "__main__":
    hafiza = komutlari_al()
    cpu_calistir(hafiza)
