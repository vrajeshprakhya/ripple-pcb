from skidl import *

# Nets
txd   = Net("TXD")
rxd   = Net("RXD")
canh  = Net("CANH")
canl  = Net("CANL")
vcc   = Net("VCC")
gnd   = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# CAN transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd      # TXD from MCU
u1[2] += gnd      # GND
u1[3] += vcc      # VCC 3.3V
u1[4] += rxd      # RXD to MCU
u1[5] += NC       # VREF unused
u1[6] += canl     # CANL
u1[7] += canh     # CANH
u1[8] += gnd      # RS to GND for high-speed mode

# 120 ohm CAN termination resistor
r1 = R_0805(value="120")
r1[1] += canh
r1[2] += canl

# 100nF decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
