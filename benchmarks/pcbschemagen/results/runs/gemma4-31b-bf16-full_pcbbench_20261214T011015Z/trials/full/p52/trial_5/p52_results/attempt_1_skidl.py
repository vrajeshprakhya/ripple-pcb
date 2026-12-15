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
u_buck[5] += NC # EN floating defaults to enabled
u_buck[6] += C_0805(value="100nF")[1]
C_0805(value="100nF")[2] += u_buck[2] # Boot cap to SW

l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += v5

# Feedback divider for 5V: Vout = 0.6V * (1 + R1/R2)
# R1=4.4k, R2=1k approx -> 0.6 * (5.4) = 3.24 (Wrong)
# Let's use R1=7.3k, R2=1k -> 0.6 * 8.3 = 4.98V
r_fb1 = R_0805(value="7.3k")
r_fb2 = R_0805(value="1k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Buck caps
C_0805(value="10uF")[1] += vin12
C_0805(value="10uF")[2] += gnd
C_0805(value="10uF")[1] += v5
C_0805(value="10uF")[2] += gnd
C_0805(value="100nF")[1] += v5
C_0805(value="100nF")[2] += gnd

# --- Power Stage 2: LDO (TLV1117-33) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5
u_ldo[1] += gnd
u_ldo[2] += v3_3
u_ldo[4] += v3_3

C_0805(value="10uF")[1] += v5
C_0805(value="10uF")[2] += gnd
C_0805(value="10uF")[1] += v3_3
C_0805(value="10uF")[2] += gnd
C_0805(value="100nF")[1] += v3_3
C_0805(value="100nF")[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24, 36, 48, 9] += v3_3
mcu[23, 35, 47, 8] += gnd
# Decoupling for MCU
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v3_3
    c_dec[2] += gnd

# Reset and Boot
mcu[7] += R_0805(value="10k")[1]
R_0805(value="10k")[2] += v3_3 # Pull-up NRST
mcu[44] += gnd # BOOT0 to GND

# Peripherals
mcu[10] += temp_adc # PA0
mcu[33] += can_tx   # PA12
mcu[32] += can_rx   # PA11

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v3_3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += can_tx
u_can[4] += can_rx
u_can[6] += can_l
u_can[7] += can_h
u_can[5] += NC # VREF unused

# CAN Decoupling
C_0805(value="100nF")[1] += v3_3
C_0805(value="100nF")[2] += gnd

ERC()
