from skidl import *

# Define Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v5 = Net("V5")
v33 = Net("V33")
canh_net = Net("CANH")
canl_net = Net("CANL")
temp_adc = Net("TEMP_ADC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Stage 1: TPS54302 Buck (12V -> 5V) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12  # VIN
u_buck[1] += gnd    # GND
u_buck[5] += vin12  # EN (Tie to VIN to enable and avoid NC net conflict)

l1 = L_0805(value="4.7uH")
u_buck[2] += l1[1]  # SW
l1[2] += v5         # VOUT

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v5
c_out_buck[2] += gnd

r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v5 += r_fb1[1]
r_fb1[2] += u_buck[4] # FB
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Stage 2: TLV1117-33 LDO (5V -> 3.3V) ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v5      # INPUT
u_ldo[1] += gnd     # ADJ/GND
u_ldo[2] += v33     # OUTPUT_1
u_ldo[4] += v33     # OUTPUT_2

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
mcu[24] += v33  # VDD_1
mcu[36] += v33  # VDD_2
mcu[48] += v33  # VDD_3
mcu[9]  += v33  # VDDA
mcu[23] += gnd  # VSS_1
mcu[35] += gnd  # VSS_2
mcu[47] += gnd  # VSS_3
mcu[8]  += gnd  # VSSA

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += v33
r_rst[2] += mcu[7]  # NRST
mcu[44] += gnd      # BOOT0

# Signal I/O
mcu[10] += temp_adc # PA0
mcu[32] += Net("CAN_RX") # PA11
mcu[33] += Net("CAN_TX") # PA12

# To avoid NC net role conflicts, we create unique nets for unused pins
unused_pins = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 
               21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 41, 
               42, 43, 45, 46]
for p in unused_pins:
    mcu[p] += Net(f"MCU_NC_{p}")

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += v33
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
can_trv = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
can_trv[3] += v33       # VCC
can_trv[2] += gnd       # GND
can_trv[8] += gnd       # RS
can_trv[1] += Net("CAN_TX") # D
can_trv[4] += Net("CAN_RX") # R
can_trv[6] += canl_net  # CANL
can_trv[7] += canh_net  # CANH
can_trv[5] += Net("CAN_VREF_NC") # VREF

# CAN Decoupling
c_dec_can = C_0805(value="100nF")
c_dec_can[1] += v33
c_dec_can[2] += gnd

ERC()
