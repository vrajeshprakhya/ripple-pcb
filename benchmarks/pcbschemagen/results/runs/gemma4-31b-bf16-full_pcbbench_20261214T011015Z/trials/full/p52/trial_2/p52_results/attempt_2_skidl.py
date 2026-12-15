from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v_buck = Net("V_BUCK")
vdd33 = Net("VDD33")
canh = Net("CANH")
canl = Net("CANL")
temp_adc = Net("TEMP_ADC")
can_tx = Net("CAN_TX")
can_rx = Net("CAN_RX")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Power Section: TPS54302 Buck ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12
u_buck[1] += gnd
u_buck[5] += NC # EN floating defaults to enabled

c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

l_buck = L_0805(value="4.7uH")
l_buck[1] += u_buck[2] # SW
l_buck[2] += v_buck

c_out_buck = C_0805(value="10uF")
c_out_buck[1] += v_buck
c_out_buck[2] += gnd

c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6] # BOOT
c_boot[2] += u_buck[2] # SW

r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v_buck += r_fb1[1]
r_fb1[2] += u_buck[4] # FB
u_buck[4] += r_fb2[1]
r_fb2[2] += gnd

c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- Power Section: TLV1117-33 LDO ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v_buck
u_ldo[1] += gnd
u_ldo[2] += vdd33
u_ldo[4] += vdd33

c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v_buck
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += vdd33
c_out_ldo[2] += gnd

c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += vdd33
c_dec_ldo[2] += gnd

# --- MCU Section: STM32F103C8T6 ---
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
# Power
mcu[24, 36, 48, 9] += vdd33 # VDD1, VDD2, VDD3, VDDA
mcu[23, 35, 47, 8] += gnd    # VSS1, VSS2, VSS3, VSSA
mcu[1] += vdd33              # VBAT

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7]           # NRST
mcu[44] += gnd               # BOOT0

# Signal Connectivity
mcu[33] += can_tx            # PA12 (CAN_TX)
mcu[32] += can_rx            # PA11 (CAN_RX)
mcu[10] += temp_adc          # PA0

# Mark all other pins as NC to satisfy ERC
unused_pins = [2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 
               21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 
               41, 42, 43, 45, 46]
for p in unused_pins:
    mcu[p] += NC

# Decoupling for MCU
for pin in [24, 36, 48]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd33
    c_dec[2] += gnd

# --- CAN Transceiver: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd33            # VCC
u_can[2] += gnd              # GND
u_can[8] += gnd              # RS (High speed)
u_can[1] += can_tx           # D (TXD)
u_can[4] += can_rx           # R (RXD)
u_can[6] += canl             # CANL
u_can[7] += canh             # CANH
u_can[5] += NC               # VREF

c_dec_can = C_0805(value="100nF")
c_dec_can[1] += vdd33
c_dec_can[2] += gnd

ERC()
