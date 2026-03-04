import serial
import struct
import time

# Ayarlar
SERIAL_PORT = 'COM3'  # FPGA'nın bağlı olduğu port
BAUD_RATE = 115200    # VHDL kodundaki CLKS_PER_BIT (434) ile uyumlu
TIMEOUT = 1

def send_float_to_fpga(value):
    try:
        # Portu aç
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=TIMEOUT)
        time.sleep(2) # Portun açılması
        packed_data = struct.pack('>f', value)
        
        print(f"Gönderilen Sayı: {value}")
        print(f"IEEE 754 Karşılığı (Hex): {packed_data.hex().upper()}")

        for b in packed_data:
            ser.write(bytes([b]))
            time.sleep(0.001)
        
        print("Veri başarıyla COM3 üzerinden FPGA'ya gönderildi.")
        ser.close()

    except Exception as e:
        print(f"Hata oluştu: {e}")

if __name__ == "__main__":
    test_value = 1.1
    send_float_to_fpga(test_value)