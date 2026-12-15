from skidl import *

# ---------- Nets ----------
txd   = Net("TXD")
rxd   = Net("RXD")
canh  = Net("CANH")
canl  = Net("CANL")
vcc   = Net("VCC")
gnd   = Net("GND")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- CAN transceiver ----------
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd      # D  - CAN transmit data input from controller
u1[2] += gnd      # GND
u1[3] += vcc      # VCC - 3.3V supply
u1[4] += rxd      # R  - CAN receive data output to controller
u1[5] += NC       # VREF - not used in this design
u1[6] += canl     # CANL bus low line
u1[7] += canh     # CANH bus high line
u1[8] += gnd      # RS tied to GND -> high-speed mode

# ---------- 120 ohm CAN bus termination ----------
r_term = R_0805(value="120")
r_term[1] += canh
r_term[2] += canl

# ---------- 100 nF decoupling on VCC ----------
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

ERC()
