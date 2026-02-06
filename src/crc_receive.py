import serial
import time

def crc3(data: bytes) -> int:
    """CRC-3 with polynomial x^3 + x + 1 (0b1011)"""
    crc = 0
    for byte in data:
        for bit_pos in range(8):
            msb = (crc & 0x04) >> 2 
            crc = (crc << 1) | ((byte >> (7 - bit_pos)) & 1)
            if msb:
                crc ^= 0x03  
            crc &= 0x00     
    return crc

ser = serial.Serial('COM8', 9600, timeout=1)
time.sleep(2)
print("Waiting for CRC-3 packets...\n")

packet_count = 0
while True:
    if ser.read(1) == b'\xAA':
        length = ser.read(1)[0]
        payload = ser.read(length)
        crc_rx = ser.read(1)[0] & 0x07 
        end_byte = ser.read(1)

        if end_byte != b'\x55':
            print(f"ERROR: Bad end byte 0x{end_byte[0]:02X}")
            continue

        crc_calc = crc3(payload)
        valid = (crc_calc == crc_rx)

        packet_count += 1
        print(f"Packet #{packet_count}")
        print(f"Data: {' '.join(f'0x{b:02X}' for b in payload)}")
        print(f"CRC RX: 0x{crc_rx:01X} | CRC Calc: 0x{crc_calc:01X} | {'✓ VALID' if valid else '✗ ERROR'}")
        print("-" * 60)