from skidl import *

# Define nets
vcc = Net("VCC")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
canh = Net("CANH")
canl = Net("CANL")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

# Power and Ground
u1[3] += vcc
u1[2] += gnd

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

# MCU Interface
u1[1] += txd  # D (TXD input)
u1[4] += rxd  # R (RXD output)

# Bus Interface
u1[7] += canh
u1[6] += canl

# Configuration
u1[8] += gnd  # RS to GND for high-speed mode
u1[5] += NC   # VREF unused

# Termination Resistor
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

ERC()
