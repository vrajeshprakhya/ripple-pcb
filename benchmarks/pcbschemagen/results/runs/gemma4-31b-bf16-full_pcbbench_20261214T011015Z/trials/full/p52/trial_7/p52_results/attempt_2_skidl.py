from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
vdd5 = Net("VDD5")
vdd33 = Net("VDD33")
canh_net = Net("CANH")
canl_net = Net("CANL")
temp_adc_net = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC  # EN floating defaults to enabled

# Boot capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# Inductor and Output
l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += vdd5

# Feedback divider
rfb1 = R_0805(value="4.7k")
rfb2 = R_0805(value="1k")
vdd5 += rfb1[1]
rfb1[2] += u_buck[4]
u_buck[4] += rfb2[1]
rfb2[2] += gnd

# Input/Output Caps
c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += vdd5
c_out_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += vdd5
u_ldo[1] += gnd
u_ldo[2] += vdd33
u_ldo[4] += vdd33

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += vdd5
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += vdd33
c_out_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power
mcu[24] += vdd33 # VDD_1
mcu[36] += vdd33 # VDD_2
mcu[48] += vdd33 # VDD_3
mcu[9]  += vdd33 # VDDA
mcu[23] += gnd   # VSS_1
mcu[35] += gnd   # VSS_2
mcu[47] += gnd   # VSS_3
mcu[8]  += gnd   # VSSA
mcu[1]  += vdd33 # VBAT

# Decoupling capacitors
for p in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd # Corrected: Decoupling goes to GND, not the pin itself

# Config
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += vdd33
mcu[44] += gnd # BOOT0 low

# I/O
mcu[10] += temp_adc_net # PA0 -> TEMP_ADC
mcu[32] += Net("CAN_RX") # PA11
mcu[33] += Net("CAN_TX") # PA12

# Mark all other MCU pins NC
unused_mcu = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for pin in unused_mcu:
    mcu[pin] += NC

# --- CAN Transceiver: SN65HVD230 ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += vdd33
can[2] += gnd
can[8] += gnd # RS = GND for high speed
can[1] += Net("CAN_TX") # D (TXD)
can[4] += Net("CAN_RX") # R (RXD)
can[7] += canh_net
can[6] += canl_net
can[5] += NC # VREF unused

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd33
c_can_dec[2] += gnd

ERC()
