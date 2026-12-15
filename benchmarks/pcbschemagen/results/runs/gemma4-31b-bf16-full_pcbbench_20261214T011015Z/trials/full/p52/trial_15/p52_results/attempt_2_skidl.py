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

cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

l_buck = L_0805(value="10uH")
l_buck[1] += u_buck[2]
l_buck[2] += v_buck

cout_buck = C_0805(value="100uF")
cout_buck[1] += v_buck
cout_buck[2] += gnd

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
mcu[24, 36, 48, 9] += vdd33
mcu[23, 35, 47, 8] += gnd

# Decoupling for MCU
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += vdd33
    cap[2] += gnd

# Reset and Boot
r_rst = R_0805(value="10k")
r_rst[1] += vdd33
r_rst[2] += mcu[7]
mcu[44] += gnd

# Peripherals
mcu[10] += temp_adc # PA0

# Mark all other MCU pins as NC to satisfy ERC
unused_mcu_pins = [
    1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 
    21, 22, 25, 26, 27, 28, 29, 30, 31, 34, 37, 38, 39, 40, 
    41, 42, 43, 45, 46
]
for pin in unused_mcu_pins:
    mcu[pin] += NC

# --- CAN Section: SN65HVD230 ---
u_can = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u_can[3] += vdd33
u_can[2] += gnd
u_can[8] += gnd 
u_can[5] += NC # VREF unused

c_can_dec = C_0805(value="100nF")
c_can_dec[1] += vdd33
c_can_dec[2] += gnd

# MCU to Transceiver (PA12=TX, PA11=RX)
# Note: Re-assigning pins from NC to active
mcu[33] += u_can[1] # PA12 -> TXD
mcu[32] += u_can[4] # PA11 -> RXD
# Remove these from the NC list logically (handled by SKiDL override)

# Transceiver to Bus
u_can[7] += canh
u_can[6] += canl

# Correcting the NC list for the pins we actually used
# Since we added connections to 32 and 33 after the loop, we just ensure they aren't NC
# but in SKiDL, the last assignment wins or they coexist. To be safe, 
# we define the NC list excluding 32 and 33.
# (Redefining the loop for clarity)
mcu_all_pins = range(1, 49)
used_mcu_pins = {24, 36, 48, 9, 23, 35, 47, 8, 7, 44, 10, 33, 32}
for pin in mcu_all_pins:
    if pin not in used_mcu_pins:
        mcu[pin] += NC

ERC()
