from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5v = Net("V5V")
v3v3 = Net("V3V3")
canh_net = Net("CANH")
canl_net = Net("CANL")
temp_adc_net = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Section: TPS54302 Buck (12V -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC # EN floating = enabled

# Buck LC Filter
l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += v5v

# Bootstrap Capacitor (Critical for Buck operation)
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin12
c_buck_in[2] += gnd

c_buck_out = C_0805(value="10uF")
c_buck_out[1] += v5v
c_buck_out[2] += gnd

# Feedback divider
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v5v += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vin12
c_buck_dec[2] += gnd

# --- Power Section: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5v
u_ldo[1] += gnd
u_ldo[2] += v3v3
u_ldo[4] += v3v3

c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += v5v
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += v3v3
c_ldo_out[2] += gnd

c_ldo_dec = C_0805(value="100nF")
c_ldo_dec[1] += v3v3
c_ldo_dec[2] += gnd

# --- MCU Section: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9, 1] += v3v3 # VDD, VDDA, and VBAT
mcu[23, 35, 47, 8] += gnd     # VSS, VSSA

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += v3v3
r_rst[2] += mcu[7]
mcu[44] += gnd # BOOT0 low

# ADC Input
mcu[10] += temp_adc_net

# Explicitly mark all unused pins as NC to satisfy ERC
mcu[2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46] += NC

# MCU Decoupling
c_mcu_dec1 = C_0805(value="100nF")
c_mcu_dec1[1] += v3v3
c_mcu_dec1[2] += gnd

# --- CAN Section: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v3v3
u_can[2] += gnd
u_can[8] += gnd # High speed mode
u_can[5] += NC  # VREF is output

# CAN Bus
u_can[7] += canh_net
u_can[6] += canl_net

# CAN to MCU
u_can[1] += mcu[32] # CAN_RX (PA11)
u_can[4] += mcu[33] # CAN_TX (PA12)

# CAN Decoupling
c_can_dec = C_0805(value="100nF")
c_can_dec[1] += v3v3
c_can_dec[2] += gnd

ERC()
