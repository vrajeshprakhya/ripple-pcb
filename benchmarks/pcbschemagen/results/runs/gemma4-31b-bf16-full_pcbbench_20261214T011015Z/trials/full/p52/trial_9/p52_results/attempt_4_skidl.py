from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5 = Net("V5")
v33 = Net("V33")
canh = Net("CANH")
canl = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: Buck Regulator (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += Net("NC_BUCK_EN") # Use unique net to avoid role conflict with other NCs

# Bootstrap Capacitor (Fixes buck_sw vs buck_boot conflict)
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += v5

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="100uF")
c_out_buck[1] += v5
c_out_buck[2] += gnd

r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: LDO (TLV1117-33) ---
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
c_dec_ldo[1] += v33
c_dec_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24, 36, 48, 9] += v33 
mcu[23, 35, 47, 8] += gnd  
# Control
r_reset = R_0805(value="10k")
mcu[7] += r_reset[1]
r_reset[2] += v33
mcu[44] += gnd 
# IO
mcu[10] += temp_adc 
mcu[33] += Net("MCU_CAN_TX") 
mcu[32] += Net("MCU_CAN_RX") 

# Mark all other pins as NC using unique nets to avoid role conflicts
unused_mcu_pins = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for i, p in enumerate(unused_mcu_pins):
    mcu[p] += Net(f"NC_MCU_{i}")

# MCU Decoupling
for p in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v33
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += v33
can[2] += gnd
can[8] += gnd 
can[1] += Net("MCU_CAN_TX") 
can[4] += Net("MCU_CAN_RX") 
can[7] += canh
can[6] += canl
can[5] += Net("NC_CAN_VREF") 

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v33
c_dec_can[2] += gnd

ERC()
