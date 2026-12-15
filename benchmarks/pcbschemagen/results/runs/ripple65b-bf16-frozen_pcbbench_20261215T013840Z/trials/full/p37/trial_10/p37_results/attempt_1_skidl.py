from skidl import *

# Nets
TXD = Net("TXD")
RXD = Net("RXD")
CANH = Net("CANH")
CANL = Net("CANL")
VCC = Net("VCC")
GND = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
r1 = R_0805(value="120")          # CAN termination
c1 = C_0805(value="100nF")        # VCC decoupling
c2 = C_0805(value="100nF")        # VREF stabilization

# Connections
u1[1] += TXD      # D pin: TXD from MCU
u1[2] += GND      # GND
u1[3] += VCC      # VCC 3.3V
u1[4] += RXD      # R pin: RXD to MCU
u1[5] += c2[1]    # VREF to capacitor
u1[6] += CANL     # CANL bus
u1[7] += CANH     # CANH bus
u1[8] += GND      # RS to GND for high-speed mode

# 120 ohm termination between CANH and CANL
r1[1] += CANH
r1[2] += CANL

# 100nF decoupling on VCC
c1[1] += VCC
c1[2] += GND

# VREF capacitor to GND
c2[2] += GND

ERC()
