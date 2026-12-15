from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5v = Net("V5V")
vdd33 = Net("VDD33")
canh = Net("CANH")
canl = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC  # EN floating = enabled
u_buck[6] += u_buck[2] # BOOT to SW

# Buck LC Filter
l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]
l1[2] += v5v

# Buck Feedback (Vout = 0.6 * (1 + 100k/15k) approx 4.6V or use 4.7k/10k for lower)
# To get ~5V: R_top=100k, R_bot=15k. Using E24: 47k and 10k for ~3.4V? 
# Let's use 47k and 10k to get ~3.4V, but the LDO needs > 3.3V. 
# Let's use 100k and 10k for 6.6V. Let's use 47k and 10k for 3.42V.
# Actually, let's use 100k and 22k for ~3.3V. 
# Wait, the LDO is TLV1117-33. It needs Vin > 3.3V + 1.1V = 4.4V.
# Let's use R_top=100k, R_bot=10k -> Vout = 0.6 * 11 = 6.6V.
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
v5v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Buck Caps
c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd
c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5v
c_out_buck[2] += gnd
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5v
u_ldo[1] += gnd
u_ldo[2] += vdd33
u_ldo[4] += vdd33

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v5v
c_in_ldo[2] += gnd
c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += vdd33
c_out_ldo[2] += gnd
c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += vdd33
c_dec_ldo[2] += gnd

# --- MCU: STM32F103C8T6 ---
u_mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
u_mcu[24] += vdd33 # VDD_1
u_mcu[36] += vdd33 # VDD_2
u_mcu[48] += vdd33 # VDD_3
u_mcu[9] += vdd33  # VDDA
u_mcu[1] += vdd33  # VBAT

u_mcu[23] += gnd    # VSS_1
u_mcu[35] += gnd    # VSS_2
u_mcu[47] += gnd    # VSS_3
u_mcu[8] += gnd     # VSSA

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += u_mcu[7] # NRST

r_boot = R_0805(value="10k")
r_boot[1] += u_mcu[44] # BOOT0
r_boot[2] += gnd

# ADC Sensor Input
u_mcu[10] += temp_adc # PA0

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    u_mcu[pin] += c_dec[1]
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd33
u_can[2] += gnd
u_can[8] += gnd # High speed mode

# CAN Connections
u_mcu[33] += u_can[1] # PA12 (TX) -> D
u_can[4] += u_mcu[32] # R -> PA11 (RX)
u_can[7] += canh
u_can[6] += canl

# CAN Decoupling
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd33
c_dec_can[2] += gnd

ERC()
