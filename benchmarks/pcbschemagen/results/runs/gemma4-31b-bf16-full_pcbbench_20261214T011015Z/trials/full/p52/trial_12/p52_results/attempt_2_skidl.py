from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5 = Net("V5")
v33 = Net("V33")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
canh_net = Net("CANH")
canl_net = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Section: TPS54302 Buck (12V -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC # EN floating defaults to enabled

# Buck LC Filter
l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += v5

# Buck Feedback (Setting ~5V)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Buck Bootstrap and Decoupling
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

c_vin_buck = C_0805(value="10uF")
c_vin_buck[1] += vin12
c_vin_buck[2] += gnd

c_vout_buck = C_0805(value="10uF")
c_vout_buck[1] += v5
c_vout_buck[2] += gnd

# --- Power Section: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5
u_ldo[1] += gnd
u_ldo[2] += v33
u_ldo[4] += v33

c_vin_ldo = C_0805(value="10uF")
c_vin_ldo[1] += v5
c_vin_ldo[2] += gnd

c_vout_ldo = C_0805(value="10uF")
c_vout_ldo[1] += v33
c_vout_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24] += v33 # VDD_1
mcu[36] += v33 # VDD_2
mcu[48] += v33 # VDD_3
mcu[9] += v33  # VDDA
mcu[23] += gnd # VSS_1
mcu[35] += gnd # VSS_2
mcu[47] += gnd # VSS_3
mcu[8] += gnd  # VSSA
mcu[1] += v33  # VBAT

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += v33
r_rst[2] += mcu[7]
mcu[44] += gnd # BOOT0

# CAN Connectivity
mcu[33] += can_tx # PA12 (CAN_TX)
mcu[32] += can_rx # PA11 (CAN_RX)

# Sensor Input
mcu[10] += temp_adc # PA0

# Mark all other pins NC to satisfy ERC
unused_mcu_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_mcu_pins:
    mcu[p] += NC

# MCU Decoupling (100nF per VDD pin)
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v33
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v33
u_can[2] += gnd
u_can[8] += gnd # RS to GND for high-speed
u_can[1] += can_tx # D (TXD)
u_can[4] += can_rx # R (RXD)
u_can[7] += canh_net
u_can[6] += canl_net
u_can[5] += NC     # VREF unused

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += v33
c_can_dec[2] += gnd

ERC()
