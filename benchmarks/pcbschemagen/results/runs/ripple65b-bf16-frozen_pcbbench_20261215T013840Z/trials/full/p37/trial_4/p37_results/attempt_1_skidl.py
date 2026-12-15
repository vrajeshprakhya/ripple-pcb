from skidl import *

# Nets
tx_d = Net("TXD")
rx_d = Net("RXD")
can_h = Net("CANH")
can_l = Net("CANL")
vdd = Net("VDD")
gnd = Net("GND")

# CAN transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += tx_d   # D: CAN transmit data input from MCU
u1[2] += gnd    # GND
u1[3] += vdd    # VCC: 3.3V supply
u1[4] += rx_d   # R: CAN receive data output to MCU
u1[5] += NC     # VREF: unused
u1[6] += can_l  # CANL
u1[7] += can_h  # CANH
u1[8] += gnd    # RS: high-speed mode

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 120 ohm CAN termination between CANH and CANL
r_term = R_0805(value="120")
r_term[1] += can_h
r_term[2] += can_l

# 100nF decoupling capacitor on VCC to GND
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

ERC()
