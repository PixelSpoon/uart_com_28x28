import serial
import struct
import numpy as np
import matplotlib.pyplot as plt

PORT = "COM3"       # <-- kendi COM portunu yaz
BAUD = 115200       # FPGA baudrate ile aynı olmalı

# Seri portu aç
ser = serial.Serial(PORT, BAUD, timeout=5)

print("Veri bekleniyor...")

expected_bytes = 784 * 4
data = ser.read(expected_bytes)

if len(data) != expected_bytes:
    print("Eksik veri geldi! Gelen byte:", len(data))
else:
    print("Veri alındı.")

    # Little-endian float (çoğu FPGA böyle gönderir)
    values = struct.unpack('<784f', data)

    # numpy array'e çevir
    img = np.array(values)

    # Eğer değerler 0-1 arasıysa 0-255 ölçekle
    if img.max() <= 1.0:
        img = img * 255

    img = img.reshape(28, 28)

    # Görüntüle
    plt.imshow(img, cmap='gray')
    plt.title("FPGA'dan Gelen 28x28 Veri")
    plt.colorbar()
    plt.show()

ser.close()
