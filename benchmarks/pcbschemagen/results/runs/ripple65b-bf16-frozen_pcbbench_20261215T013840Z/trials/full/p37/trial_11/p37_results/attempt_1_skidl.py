from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
txd   = Net("TXD")     # MCU transmit data input to transceiver
rxd   = Net("RXD")     # MCU receive data output from transceiver
canh  = Net("CANH")    # CAN bus high line
canl  = Net("CANL")    # CAN bus low line
vdd   = Net("VDD")     # 3.3 V supply
gnd   = Net("GND")     # Ground
vref  = Net("VREF")    # VCC/2 reference output

# ------------------------------------------------------------------
# IC: SN65HVD230 CAN transceiver
# ------------------------------------------------------------------
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd           # D  - CAN transmit data input (TXD from controller)
u1[2] += gnd           # GND
u1[3] += vdd           # VCC - 3.3 V supply
u1[4] += rxd           # R  - CAN receive data output (RXD to controller)
u1[5] += vref          # VREF - VCC/2 reference output
u1[6] += canl          # CANL - CAN bus low line
u1[7] += canh          # CANH - CAN bus high line
u1[8] += gnd           # RS  - GND = high-speed mode

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# 120 ohm CAN bus termination between CANH and CANL
# ------------------------------------------------------------------
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

# ------------------------------------------------------------------
# 100 nF decoupling capacitor on VCC to GND
# ------------------------------------------------------------------
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# ------------------------------------------------------------------
# 100 nF capacitor from VREF to GND (VREF must be connected)
# ------------------------------------------------------------------
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

ERC()
