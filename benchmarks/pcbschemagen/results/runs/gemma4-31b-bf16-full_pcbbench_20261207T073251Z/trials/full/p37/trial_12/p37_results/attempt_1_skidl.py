from skidl import *

# Define nets
vcc = Net("VCC")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
canh = Net("CANH")
canl = Net("CANL")

# Component Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

# Power and Ground
u1[3] += vcc
u1[2] += gnd

# Decoupling Capacitor
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

# Mode Selection (RS to GND for high-speed)
u1[8] += gnd

# Data I/O
u1[1] += txd
u1[4] += rxd

# CAN Bus Lines
u1[7] += canh
u1[6] += canl

# Termination Resistor (120 Ohm between CANH and CANL)
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

# Unused pins
u1[5] += NC

ERC()
