import serial
import struct
import time

# --- AYARLAR ---
SERIAL_PORT = 'COM3'
BAUD_RATE = 115200
FILE_NAME = 'veriler.txt' # Senin 28x28'lik dosyanın adı

def send_txt_data():
    try:
        # 1. Dosyadan verileri oku
        FILE_NAME= r'c:\Users\Ahmet B\Desktop\pix.txt'
        with open(FILE_NAME, 'r') as f:
            # .split() boşluk, tab ve yeni satır karakterlerini otomatik ayırır
            raw_data = f.read().split()
            
            # Sayıları float listesine çevir (Örn: "1.23456" -> 1.23456)
            float_list = [float(x) for x in raw_data]

        # 784 (28x28) kontrolü
        if len(float_list) != 784:
            print(f"Uyarı: Dosyada {len(float_list)} sayı bulundu. 784 olması bekleniyordu.")
            # Eğer eksik/fazla varsa devam edip etmemek sana kalmış
            if len(float_list) < 784: return 

        # 2. Seri Portu Yapılandır
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        time.sleep(2) # portun kendine gelmesi için süre
        
        print(f"Haberleşme başladı. {len(float_list)} adet veri gönderiliyor...")

        # 3. Veri Gönderim Döngüsü
        for i, val in enumerate(float_list):
            # IEEE-754 Big-endian float paketleme
            packed_data = struct.pack('>f', val)
            ser.write(packed_data)
            
            # Senkronizasyon payı
            # 0.005 (5ms) ekstra güvenli bir süre
            time.sleep(0.005)
            
            if (i + 1) % 28 == 0:
                print(f"Satır { (i+1)//28 }/28 tamamlandı...")

        print("Tüm veriler başarıyla gönderildi!")
        ser.close()

    except Exception as e:
        print(f"Bir hata oluştu: {e}")

if __name__ == "__main__":
    send_txt_data()