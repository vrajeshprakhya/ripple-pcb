from skidl import *

# Define nets
TXD   = Net("TXD")
RXD   = Net("RXD")
CANH  = Net("CANH")
CANL  = Net("CANL")
VCC   = Net("VCC")
GND   = Net("GND")

# Instantiate SN65HVD230 transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += TXD      # D: TXD from MCU
u1[2] += GND      # GND
u1[3] += VCC      # VCC: 3.3V
u1[4] += RXD      # R: RXD to MCU
u1[5] += NC       # VREF: unused
u1[6] += CANL     # CANL bus line
u1[7] += CANH     # CANH bus line
u1[8] += GND      # RS: GND for high-speed mode

# 120 ohm termination resistor between CANH and CANL
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_term = R_0805(value="120")
r_term[1] += CANH
r_term[2] += CANL

# 100nF decoupling capacitor on VCC
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c_dec = C_0805(value="100nF")
c_dec[1] += VCC
c_dec[2] += GND

ERC()
