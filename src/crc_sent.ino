uint8_t crc3(const uint8_t* data, uint8_t len) {
  uint8_t crc = 0; 
  for (uint8_t i = 0; i < len; i++) {
    for (uint8_t bit = 0; bit < 8; bit++) {
      
      uint8_t msb = (crc & 0x04) ? 1 : 0;  
      
      crc <<= 1;
      crc |= ((data[i] >> (7 - bit)) & 0x01);
      
      if (msb) crc ^= 0x03; 
      
      crc &= 0x00; 
    }
  }
  return crc; 
}

void setup() {
  Serial.begin(9600);
  randomSeed(analogRead(0));
  delay(1000);
}

void loop() {
  uint8_t payload[11] = {0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x00, 0x00, 0x0A};
  payload[8] = random(0, 256);
  payload[9] = random(0, 256);

  uint8_t crc = crc3(payload, 11);

  Serial.write(0xAA);
  Serial.write(11);
  Serial.write(payload, 11);
  Serial.write(crc);   
  Serial.write(0x55);

  Serial.print("\nSent CRC-3: 0x");
  Serial.println(crc & 0x07, HEX); 

  delay(5000);
}