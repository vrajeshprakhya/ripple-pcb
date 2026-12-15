from skidl import *

# Nets
txd   = Net("TXD")
rxd   = Net("RXD")
canh  = Net("CANH")
canl  = Net("CANL")
vcc   = Net("VCC")   # 3.3V supply
gnd   = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# CAN transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd          # TXD input from MCU
u1[2] += gnd          # GND
u1[3] += vcc          # VCC 3.3V
u1[4] += rxd          # RXD output to MCU
u1[5] += NC           # VREF unused
u1[6] += canl         # CANL bus line
u1[7] += canh         # CANH bus line
u1[8] += gnd          # RS -> GND = high-speed mode

# 120 ohm CAN bus termination between CANH and CANL
r1 = R_0805(value="120")
r1[1] += canh
r1[2] += canl

# 100nF decoupling capacitor on VCC to GND
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
