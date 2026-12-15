from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5 = Net("V5")
v33 = Net("V33")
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
u_buck[6] += u_buck[2] # BOOT to SW

# Buck LC Filter
l1 = L_0805(value="10uH")
u_buck[2] += l1[1]
l1[2] += v5

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5
c_out_buck[2] += gnd

# Feedback for ~5V (Vref=0.6V, R1=75k, R2=10k)
r_fb1 = R_0805(value="75k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4]
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

# Decoupling for Buck
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (5V -> 3.3V) ---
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
c_dec_ldo[1] += v5
c_dec_ldo[2] += gnd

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

# Control/Config
mcu[7] += R_0805(value="10k")[1] # NRST pullup
R_0805(value="10k")[2] # This is a dummy for the logic, let's fix:
r_rst = R_0805(value="10k")
mcu[7] += r_rst[1]
r_rst[2] += v33

mcu[44] += gnd # BOOT0

# I/O
mcu[10] += temp_adc # PA0
mcu[32] += can_rx   # PA11
mcu[33] += can_tx   # PA12

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    mcu[pin] += c_dec[1]
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += v33 # VCC
u_can[2] += gnd # GND
u_can[8] += gnd # RS (High speed)
u_can[1] += can_tx # D (TXD)
u_can[4] += can_rx # R (RXD)
u_can[6] += can_l  # CANL
u_can[7] += can_h  # CANH

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v33
c_dec_can[2] += gnd

ERC()
