from skidl import *

# Nets
txd   = Net("TXD")
rxd   = Net("RXD")
canh  = Net("CANH")
canl  = Net("CANL")
vcc   = Net("VCC")     # 3.3V supply
gnd   = Net("GND")

# IC: SN65HVD230 CAN transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd           # D  - CAN transmit data input (from MCU)
u1[2] += gnd           # GND
u1[3] += vcc           # VCC - 3.3V supply
u1[4] += rxd           # R  - CAN receive data output (to MCU)
u1[5] += NC            # VREF - unused in this design
u1[6] += canl          # CANL - CAN bus low line
u1[7] += canh          # CANH - CAN bus high line
u1[8] += gnd           # RS  - tied to GND for high-speed mode

# Passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 120 ohm CAN bus termination between CANH and CANL
r1 = R_0805(value="120")
r1[1] += canh
r1[2] += canl

# 100nF decoupling capacitor on VCC to GND
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
