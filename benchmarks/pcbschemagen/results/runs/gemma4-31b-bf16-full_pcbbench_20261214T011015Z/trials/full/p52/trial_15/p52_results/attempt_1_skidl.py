from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v_buck = Net("V_BUCK")
vdd33 = Net("VDD33")
canh = Net("CANH")
canl = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Section: TPS54302 Buck (12V -> ~5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC  # EN floating = enabled
u_buck[6] += u_buck[2] # BOOT to SW

# Buck Filter
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

l_buck = L_0805(value="10uH")
l_buck[1] += u_buck[2]
l_buck[2] += v_buck

cout_buck = C_0805(value="100uF")
cout_buck[1] += v_buck
cout_buck[2] += gnd

# Feedback for ~5.2V (R1=33k, R2=10k)
r_fb1 = R_0805(value="33k")
r_fb2 = R_0805(value="10k")
v_buck += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# --- Power Section: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_buck
u_ldo[1] += gnd
u_ldo[2] += vdd33
u_ldo[4] += vdd33

cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v_buck
cin_ldo[2] += gnd

cout_ldo = C_0805(value="10uF")
cout_ldo[1] += vdd33
cout_ldo[2] += gnd

# --- MCU Section: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")

# Power & Ground
mcu[24, 36, 48, 9] += vdd33 # VDD and VDDA
mcu[23, 35, 47, 8] += gnd    # VSS and VSSA

# Decoupling for MCU
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7] # NRST

mcu[44] += gnd # BOOT0

# Sensor Input
mcu[10] += temp_adc # PA0

# --- CAN Section: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd33
u_can[2] += gnd
u_can[8] += gnd # RS to GND for high speed

# CAN Transceiver Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd33
c_can_dec[2] += gnd

# MCU to Transceiver
mcu[33] += u_can[1] # PA12 (TX) -> D (TXD)
mcu[32] += u_can[4] # PA11 (RX) -> R (RXD)

# Transceiver to Bus
u_can[7] += canh
u_can[6] += canl

# Unused MCU pins (minimal set for brevity, usually all NC'd in full design)
# Marking only a few explicitly as per instructions
mcu[1] += NC # VBAT

ERC()
