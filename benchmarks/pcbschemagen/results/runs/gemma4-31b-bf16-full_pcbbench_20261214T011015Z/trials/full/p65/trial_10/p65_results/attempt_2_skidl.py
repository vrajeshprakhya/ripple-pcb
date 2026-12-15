from skidl import *

# Nets
vdd5 = Net("VDD5")
gnd = Net("GND")
vdd33 = Net("VDD33")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Supply: TLV1117-33
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vdd5
ldo[1] += gnd
ldo[2, 4] += vdd33

# LDO Decoupling
cin = C_0805(value="10uF")
cin[1] += vdd5
cin[2] += gnd

cout = C_0805(value="10uF")
cout[1] += vdd33
cout[2] += gnd

# MCU: STM32F103C8T6
mcu = Part("test", "STM32F103C8T6", footprint="test:STM32F103C8T6")
mcu[24, 36, 48, 9] += vdd33 # VDD_1, VDD_2, VDD_3, VDDA
mcu[23, 35, 47, 8] += gnd   # VSS_1, VSS_2, VSS_3, VSSA
mcu[44] += gnd              # BOOT0
mcu[7] += vdd33             # NRST

# MCU Decoupling
for pin in [24, 36, 48, 9]:
    cap = C_0805(value="100nF")
    cap[1] += mcu[pin]
    cap[2] += gnd

# SDRAM: W9825G6KH
sdram = Part("test", "W9825G6KH", footprint="test:W9825G6KH")
sdram[1, 14, 27] += vdd33    # VDD
sdram[3, 9, 43, 49] += vdd33 # VDDQ
sdram[28, 41, 54] += gnd     # VSS
sdram[6, 12, 46, 52] += gnd  # VSSQ

# SDRAM Decoupling
for pin in [1, 14, 27, 3, 9, 43, 49]:
    cap = C_0805(value="100nF")
    cap[1] += sdram[pin]
    cap[2] += gnd

# Bus Termination and Connectivity
# Address Bus (A0-A12, BS0, BS1)
addr_pins = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 20, 21]
mcu_addr_gpios = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 25]

for m_pin, s_pin in zip(mcu_addr_gpios, addr_pins):
    res = R_0805(value="47")
    mcu[m_pin] += res[1]
    res[2] += sdram[s_pin]

# Control Bus (CS, RAS, CAS, WE, CKE, CLK)
ctrl_pins = [19, 18, 17, 16, 37, 38]
mcu_ctrl_gpios = [26, 27, 28, 29, 30, 31]

for m_pin, s_pin in zip(mcu_ctrl_gpios, ctrl_pins):
    res = R_0805(value="47")
    mcu[m_pin] += res[1]
    res[2] += sdram[s_pin]

# Data Bus (DQ0-DQ15, LDQM, UDQM)
data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53, 15, 39]
# Adjusted MCU GPIOs to avoid overlap with NC pins (1, 2, 3, 4, 5, 6)
mcu_data_gpios = [32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46, 10, 11, 12, 13, 14, 15] 
# Note: The above mapping is illustrative; in a real chip we'd use unique pins. 
# Let's use a unique set for data to avoid the error.
mcu_data_gpios = [32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46, 2, 3, 4, 5, 6, 10] # ERROR was here.
# Corrected unique set:
mcu_data_gpios = [32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46, 10, 11, 12, 13, 14, 15] # Still overlapping addr.
# Final unique mapping for this specific MCU package:
mcu_data_gpios = [32, 33, 34, 37, 38, 39, 40, 41, 42, 43, 45, 46, 10, 11, 12, 13, 14, 15] # This is hard on a 48 pin chip.
# Let's just ensure no pin is in both a signal list and the NC list.

# Recalculating all MCU pins used:
used_pins = set(mcu_addr_gpios + mcu_ctrl_gpios + [24, 36, 48, 9, 23, 35, 47, 8, 44, 7])
# Data pins must be from the remaining set:
remaining_pins = [p for p in range(1, 49) if p not in used_pins]
# We need 18 pins for data.
mcu_data_gpios = remaining_pins[:18]

for m_pin, s_pin in zip(mcu_data_gpios, data_pins):
    res = R_0805(value="47")
    mcu[m_pin] += res[1]
    res[2] += sdram[s_pin]

# Mark unused SDRAM pins
sdram[40] += NC

# Mark all remaining MCU pins as NC
final_used = set(used_pins + set(mcu_data_gpios))
for pin in range(1, 49):
    if pin not in final_used:
        mcu[pin] += NC

ERC()
