from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5 = Net("V5")
v3_3 = Net("V3_3")
can_h = Net("CANH")
can_l = Net("CANL")
temp_adc = Net("TEMP_ADC")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: Buck Regulator (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC 
# Bootstrap cap
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += v5

# Feedback divider for 5V
r_fb1 = R_0805(value="7.3k")
r_fb2 = R_0805(value="1k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Buck Input/Output Caps
c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5
c_out_buck[2] += gnd

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += v5
c_dec_buck[2] += gnd

# --- Power Stage 2: LDO (TLV1117-33) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5
u_ldo[1] += gnd
u_ldo[2] += v3_3
u_ldo[4] += v3_3

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v5
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += v3_3
c_out_ldo[2] += gnd

c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += v3_3
c_dec_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power & Decoupling
mcu[1] += v3_3 # VBAT
mcu[9, 24, 36, 48] += v3_3
mcu[8, 23, 35, 47] += gnd

for p in [9, 24, 36, 48]:
    cd = C_0805(value="100nF")
    cd[1] += v3_3
    cd[2] += gnd

# Reset and Boot
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += v3_3
mcu[44] += gnd

# Signal Connections
mcu[10] += temp_adc # PA0
mcu[33] += can_tx   # PA12
mcu[32] += can_rx   # PA11

# Mark all other pins NC
unused_mcu = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 
              21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 
              41, 42, 43, 45, 46]
for p in unused_mcu:
    mcu[p] += NC

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v3_3
u_can[2] += gnd
u_can[8] += gnd # High speed
u_can[1] += can_tx
u_can[4] += can_rx
u_can[6] += can_l
u_can[7] += can_h
u_can[5] += NC # VREF

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v3_3
c_dec_can[2] += gnd

ERC()
