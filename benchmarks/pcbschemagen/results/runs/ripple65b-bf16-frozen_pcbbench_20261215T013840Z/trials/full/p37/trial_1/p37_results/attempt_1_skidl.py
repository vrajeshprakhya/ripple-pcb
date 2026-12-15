from skidl import *

# Nets
txd = Net("TXD")
rxd = Net("RXD")
canh = Net("CANH")
canl = Net("CANL")
vdd = Net("VDD")  # 3.3V supply
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# CAN transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd      # D: CAN transmit data input from MCU
u1[2] += gnd      # GND
u1[3] += vdd      # VCC: 3.3V supply
u1[4] += rxd      # R: CAN receive data output to MCU
u1[5] += NC       # VREF: unused
u1[6] += canl     # CANL
u1[7] += canh     # CANH
u1[8] += gnd      # RS: tied to GND for high-speed mode

# 120 ohm termination resistor between CANH and CANL
r_term = R_0805(value="120")
canh += r_term[1]
r_term[2] += canl

# 100nF decoupling capacitor on VCC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
