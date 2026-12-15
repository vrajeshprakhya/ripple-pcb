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

# Instantiate Components
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
c1 = C_0805(value="100nF")
r_term = R_0805(value="120")

# IC Connections
u1[1] += txd        # D: CAN transmit data input
u1[2] += gnd        # GND
u1[3] += vcc        # VCC
u1[4] += rxd        # R: CAN receive data output
u1[5] += NC         # VREF: Reference output (unused)
u1[6] += canl       # CANL
u1[7] += canh       # CANH
u1[8] += gnd        # RS: GND for high-speed mode

# Decoupling Capacitor
c1[1] += vcc
c1[2] += gnd

# Termination Resistor
r_term[1] += canh
r_term[2] += canl

ERC()
