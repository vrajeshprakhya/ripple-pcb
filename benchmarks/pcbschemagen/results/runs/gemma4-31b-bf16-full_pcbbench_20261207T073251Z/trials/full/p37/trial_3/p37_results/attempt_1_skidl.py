from skidl import *

# Define Nets
vcc = Net("VCC")
gnd = Net("GND")
txd = Net("TXD")
rxd = Net("RXD")
canh = Net("CANH")
canl = Net("CANL")

# Component Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")

# Power and Ground Connections
u1[3] += vcc    # VCC
u1[2] += gnd    # GND

# Decoupling Capacitor
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

# MCU Interface
u1[1] += txd    # D (TXD input)
u1[4] += rxd    # R (RXD output)

# Bus Interface
u1[7] += canh   # CANH
u1[6] += canl   # CANL

# Mode Selection: RS to GND for high-speed mode
u1[8] += gnd    # RS

# Unused Pins
u1[5] += NC     # VREF

# Termination Resistor (120 Ohm between CANH and CANL)
rt = R_0805(value="120")
rt[1] += canh
rt[2] += canl

ERC()
