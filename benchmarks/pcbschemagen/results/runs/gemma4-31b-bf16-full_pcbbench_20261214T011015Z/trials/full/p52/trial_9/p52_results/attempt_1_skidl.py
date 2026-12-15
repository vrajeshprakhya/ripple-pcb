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
u_buck[5] += NC # EN floating = enabled
u_buck[6] += u_buck[2] # BOOT to SW

# Buck Filter & Feedback
l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += v5

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="100uF")
c_out_buck[1] += v5
c_out_buck[2] += gnd

# Feedback: Vout = 0.8 * (1 + R1/R2) -> 4.56V
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Decoupling for Buck
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: LDO (TLV1117-33) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5
u_ldo[1] += gnd
u_ldo[2] += v33
u_ldo[4] += v33 # Output 2 tied to Output 1

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v5
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += v33
c_out_ldo[2] += gnd

# Decoupling for LDO
c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += v33
c_dec_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24, 36, 48, 9] += v33 # VDD1, VDD2, VDD3, VDDA
mcu[23, 35, 47, 8] += gnd  # VSS1, VSS2, VSS3, VSSA
# Control
mcu[7] += R_0805(value="10k")[1] # NRST pullup
R_0805(value="10k")[2] # This is a shorthand, let's do it properly:
r_reset = R_0805(value="10k")
mcu[7] += r_reset[1]
r_reset[2] += v33

mcu[44] += gnd # BOOT0 to GND
# IO
mcu[10] += temp_adc # PA0 as TEMP_ADC
mcu[33] += Net("MCU_CAN_TX") # PA12
mcu[32] += Net("MCU_CAN_RX") # PA11

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v33
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can[3] += v33
can[2] += gnd
can[8] += gnd # RS to GND for high-speed
can[1] += Net("MCU_CAN_TX") # D pin (TXD)
can[4] += Net("MCU_CAN_RX") # R pin (RXD)
can[7] += canh
can[6] += canl
can[5] += NC # VREF unused

# CAN Decoupling
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v33
c_dec_can[2] += gnd

ERC()
