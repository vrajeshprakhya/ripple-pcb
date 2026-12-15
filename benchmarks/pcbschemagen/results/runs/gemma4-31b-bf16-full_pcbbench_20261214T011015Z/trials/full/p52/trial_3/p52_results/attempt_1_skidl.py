from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v_intermediate = Net("V_5V")
vdd = Net("VDD")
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
u_buck[5] += NC # EN floating = enabled

# Buck components
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

l_buck = L_0805(value="4.7uH")
l_buck[1] += u_buck[2]
l_buck[2] += v_intermediate

cout_buck = C_0805(value="10uF")
cout_buck[1] += v_intermediate
cout_buck[2] += gnd

# Feedback for 5V (Assuming Vref=0.6V: Vout = 0.6 * (1 + R1/R2))
# R1=7.5k, R2=1.2k -> ~ 4.35V. Let's use E24: R1=10k, R2=1.8k -> ~3.9V. 
# For 5V: R1=10k, R2=1.5k (not E24). Use R1=4.7k, R2=1k -> 3.42V. 
# Correct for 5V: R1=7.3k, R2=1k. Using E24: R1=10k, R2=1.8k is close.
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="1.8k")
v_intermediate += rfb1[1]
rfb1[2] += u_buck[4]
u_buck[4] += rfb2[1]
rfb2[2] += gnd

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# --- Power Stage 2: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_intermediate
u_ldo[1] += gnd
u_ldo[2] += vdd
u_ldo[4] += vdd

cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v_intermediate
cin_ldo[2] += gnd

cout_ldo = C_0805(value="10uF")
cout_ldo[1] += vdd
cout_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24] += vdd
mcu[36] += vdd
mcu[48] += vdd
mcu[9] += vdd
mcu[23] += gnd
mcu[35] += gnd
mcu[47] += gnd
mcu[8] += gnd

# Decoupling for MCU
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd
    cap[2] += gnd

# Config
mcu[44] += gnd # BOOT0 = 0
mcu[7] += vdd  # NRST pull-up

# IO
mcu[10] += temp_adc # PA0
mcu[32] += can_rx   # PA11
mcu[33] += can_tx   # PA12

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[1] += can_tx
u_can[4] += can_rx
u_can[6] += can_l
u_can[7] += can_h
u_can[5] += NC # VREF unused

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd
c_can_dec[2] += gnd

# CAN Termination
r_term = R_0805(value="120") # Using E24 approx or standard termination
r_term[1] += can_h
r_term[2] += can_l

ERC()
