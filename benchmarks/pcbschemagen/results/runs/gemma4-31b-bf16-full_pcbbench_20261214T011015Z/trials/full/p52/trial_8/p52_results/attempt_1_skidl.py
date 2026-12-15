from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5v = Net("V5V")
v3v3 = Net("V3V3")
canh_net = Net("CANH")
canl_net = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V to 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC # EN floating defaults to enabled

# Buck Feedback for ~5V: Vout = 0.6 * (1 + R1/R2)
# R1=6.8k, R2=1.2k -> ~4.0V. Let's use R1=10k, R2=1.5k -> ~4.6V. 
# For 5V: R1=6.8k, R2=1k -> 4.68V. Let's use R1=10k, R2=1.5k for stability.
r_fb1 = R_0805(value="10k")
r_fb2 = R_0805(value="1.5k")
u_buck[4] += r_fb1[1]
r_fb1[2] += r_fb2[1]
r_fb2[2] += gnd
u_buck[4] += r_fb2[1] # FB connected to the divider node

# Buck LC Filter
l_buck = L_0805(value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += v5v

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5v
c_out_buck[2] += gnd

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# --- Power Stage 2: TLV1117-33 LDO (5V to 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5v
u_ldo[1] += gnd
u_ldo[2] += v3v3
u_ldo[4] += v3v3

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v5v
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += v3v3
c_out_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24] += v3v3 # VDD_1
mcu[36] += v3v3 # VDD_2
mcu[48] += v3v3 # VDD_3
mcu[9] += v3v3  # VDDA
mcu[23] += gnd  # VSS_1
mcu[35] += gnd  # VSS_2
mcu[47] += gnd  # VSS_3
mcu[8] += gnd   # VSSA
mcu[1] += v3v3  # VBAT

# Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v3v3
    c_dec[2] += gnd

# Config
mcu[44] += gnd # BOOT0
r_rst = R_0805(value="10k")
r_rst[1] += v3v3
r_rst[2] += mcu[7] # NRST

# ADC Input
mcu[10] += temp_adc # PA0

# CAN Interface
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
mcu[33] += can_tx # PA12
mcu[32] += can_rx # PA11

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v3v3
u_can[2] += gnd
u_can[8] += gnd # RS = High speed
u_can[1] += can_tx
u_can[4] += can_rx
u_can[6] += canl_net
u_can[7] += canh_net
u_can[5] += NC # VREF unused

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += v3v3
c_can_dec[2] += gnd

ERC()
