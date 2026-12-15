from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5 = Net("V5")
v33 = Net("V33")
can_h = Net("CANH")
can_l = Net("CANL")
temp_adc = Net("TEMP_ADC")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC 

# Boot capacitor between BOOT (6) and SW (2)
c_boot = C_0805(value="100nF")
u_buck[6] += c_boot[1]
c_boot[2] += u_buck[2]

l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += v5

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5
c_out_buck[2] += gnd

r_fb1 = R_0805(value="75k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5
u_ldo[1] += gnd
u_ldo[2] += v33
u_ldo[4] += v33

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v5
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += v33
c_out_ldo[2] += gnd

c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += v5
c_dec_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24] += v33 
mcu[36] += v33 
mcu[48] += v33 
mcu[9] += v33  
mcu[23] += gnd 
mcu[35] += gnd 
mcu[47] += gnd 
mcu[8] += gnd  
mcu[1] += v33  

# Reset & Boot
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += v33
mcu[44] += gnd 

# I/O
mcu[10] += temp_adc 
mcu[32] += can_rx   
mcu[33] += can_tx   

# Mark all other pins NC
unused_mcu_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu_pins:
    mcu[pin] += NC

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    mcu[pin] += c_dec[1]
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v33 
u_can[2] += gnd 
u_can[8] += gnd 
u_can[1] += can_tx 
u_can[4] += can_rx 
u_can[6] += can_l  
u_can[7] += can_h  
u_can[5] += NC # VREF

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v33
c_dec_can[2] += gnd

ERC()
