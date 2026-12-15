from skidl import *

# Nets / power rails
TXD  = Net("TXD")    # MCU transmit input to transceiver
RXD  = Net("RXD")    # MCU receive output from transceiver
CANH = Net("CANH")   # CAN bus high line
CANL = Net("CANL")   # CAN bus low line
VDD  = Net("VDD")    # 3.3 V supply
GND  = Net("GND")    # Ground

# CAN bus transceiver
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += TXD      # D  - CAN transmit data input (TXD from controller)
u1[2] += GND      # GND
u1[3] += VDD      # VCC - 3.3 V supply
u1[4] += RXD      # R  - CAN receive data output (RXD to controller)
u1[5] += NC       # VREF - unused
u1[6] += CANL     # CANL - CAN bus low line
u1[7] += CANH     # CANH - CAN bus high line
u1[8] += GND      # RS - tied to GND for high-speed mode

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 120 ohm CAN bus termination resistor between CANH and CANL
r_term = R_0805(value="120")
r_term[1] += CANH
r_term[2] += CANL

# 100nF decoupling capacitor on VCC to GND
c_dec = C_0805(value="100nF")
c_dec[1] += VDD
c_dec[2] += GND

ERC()
