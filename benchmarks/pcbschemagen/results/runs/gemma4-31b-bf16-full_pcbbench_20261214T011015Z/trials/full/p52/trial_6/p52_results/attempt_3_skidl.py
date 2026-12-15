from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v_buck = Net("V_BUCK")
vdd_3v3 = Net("VDD_3V3")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")
can_h = Net("CANH")
can_l = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage: Buck Regulator (TPS54302) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC 

# Topology Fix: Use a capacitor between SW and BOOT to avoid role conflict
c_boot = C_0805(value="100nF")
u_buck[2] += c_boot[1]
c_boot[2] += u_buck[6]

l_buck = L_0805(value="10uH")
u_buck[2] += l_buck[1]
l_buck[2] += v_buck

c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin12
c_buck_in[2] += gnd

c_buck_out = C_0805(value="10uF")
c_buck_out[1] += v_buck
c_buck_out[2] += gnd

# Feedback for ~6.6V
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="10k")
v_buck += r_fb_top[1]
r_fb_top[2] += u_buck[4]
u_buck[4] += r_fb_bot[1]
r_fb_bot[2] += gnd

# --- Power Stage: LDO Regulator (TLV1117-33) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_buck
u_ldo[1] += gnd
u_ldo[2] += vdd_3v3
u_ldo[4] += vdd_3v3

c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += v_buck
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += vdd_3v3
c_ldo_out[2] += gnd

# --- MCU: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24] += vdd_3v3 # VDD_1
mcu[36] += vdd_3v3 # VDD_2
mcu[48] += vdd_3v3 # VDD_3
mcu[9] += vdd_3v3  # VDDA
mcu[23] += gnd     # VSS_1
mcu[35] += gnd     # VSS_2
mcu[47] += gnd     # VSS_3
mcu[8] += gnd      # VSSA
mcu[1] += vdd_3v3  # VBAT

# Decoupling
for p in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd_3v3
    c_dec[2] += gnd

# Config
r_rst = R_0805(value="10k")
r_rst[1] += vdd_3v3
r_rst[2] += mcu[7]
mcu[44] += gnd # BOOT0

# I/O
mcu[33] += can_tx    # PA12
mcu[32] += can_rx    # PA11
mcu[10] += temp_adc  # PA0

# Mark all other pins NC
unused_mcu = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46]
for p in unused_mcu:
    mcu[p] += NC

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd_3v3
u_can[2] += gnd
u_can[8] += gnd      # RS
u_can[1] += can_tx   # D
u_can[4] += can_rx   # R
u_can[7] += can_h    # CANH
u_can[6] += can_l    # CANL
u_can[5] += NC       # VREF

c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd_3v3
c_can_dec[2] += gnd

ERC()
