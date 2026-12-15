from skidl import *

# Define Nets
vcc = Net("VCC")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
canh = Net("CANH")
canl = Net("CANL")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate CAN Transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

# Connect Power and Ground
u1[3] += vcc  # VCC
u1[2] += gnd  # GND

# Connect MCU Interface
u1[1] += txd  # D (TXD input)
u1[4] += rxd  # R (RXD output)

# Connect CAN Bus Lines
u1[7] += canh # CANH
u1[6] += canl # CANL

# Configuration: RS to GND for high-speed mode
u1[8] += gnd  # RS

# Unused pins
u1[5] += NC   # VREF

# Decoupling capacitor (100nF)
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

# Termination Resistor (120 ohm)
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

ERC()
