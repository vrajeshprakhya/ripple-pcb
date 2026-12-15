from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5v = Net("V5V")
vdd33 = Net("VDD33")
canh = Net("CANH")
canl = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V -> ~6.6V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC  # EN floating = enabled

# Bootstrap Capacitor: BOOT to SW
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += v5v

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
v5v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5v
c_out_buck[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (6.6V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5v
u_ldo[1] += gnd
u_ldo[2] += vdd33
u_ldo[4] += vdd33

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v5v
c_in_ldo[2] += gnd
c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += vdd33
c_out_ldo[2] += gnd
c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += vdd33
c_dec_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
u_mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
u_mcu[24] += vdd33 # VDD_1
u_mcu[36] += vdd33 # VDD_2
u_mcu[48] += vdd33 # VDD_3
u_mcu[9] += vdd33  # VDDA
u_mcu[1] += vdd33  # VBAT

u_mcu[23] += gnd    # VSS_1
u_mcu[35] += gnd    # VSS_2
u_mcu[47] += gnd    # VSS_3
u_mcu[8] += gnd     # VSSA

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += u_mcu[7] 

r_boot = R_0805(value="10k")
r_boot[1] += u_mcu[44] 
r_boot[2] += gnd

# Signal connections
u_mcu[10] += temp_adc # PA0

# CAN Connections
mcu_tx = Net("MCU_TX")
mcu_rx = Net("MCU_RX")
u_mcu[33] += mcu_tx # PA12
u_mcu[32] += mcu_rx # PA11

# Mark all other MCU pins as NC
unused_mcu_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu_pins:
    u_mcu[pin] += NC

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    u_mcu[pin] += c_dec[1]
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd33
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[5] += NC  # VREF

u_can[1] += mcu_tx # D pin
u_can[4] += mcu_rx # R pin
u_can[7] += canh
u_can[6] += canl

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd33
c_dec_can[2] += gnd

ERC()
