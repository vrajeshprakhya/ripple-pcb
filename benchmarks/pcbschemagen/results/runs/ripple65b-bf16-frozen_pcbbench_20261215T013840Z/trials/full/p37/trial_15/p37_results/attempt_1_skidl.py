from skidl import *

# ---------- Nets ----------
tx_d   = Net("TXD")     # MCU transmit data input to transceiver
rx_d   = Net("RXD")     # MCU receive data output from transceiver
can_h  = Net("CANH")    # CAN bus high line
can_l  = Net("CANL")    # CAN bus low line
vcc    = Net("VCC")     # 3.3V supply
gnd    = Net("GND")     # Ground
vref   = Net("VREF")    # Transceiver reference output (VCC/2)

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- CAN transceiver ----------
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += tx_d        # D  - CAN transmit data input (TXD from controller)
u1[2] += gnd         # GND - Ground
u1[3] += vcc         # VCC - 3.3V supply
u1[4] += rx_d        # R  - CAN receive data output (RXD to controller)
u1[5] += vref        # VREF - VCC/2 reference output
u1[6] += can_l       # CANL - CAN bus low line
u1[7] += can_h       # CANH - CAN bus high line
u1[8] += gnd         # RS - tied to GND for high-speed mode

# ---------- 120 ohm CAN bus termination between CANH and CANL ----------
r1 = R_0805(value="120")
r1[1] += can_h
r1[2] += can_l

# ---------- 100nF decoupling capacitor on VCC ----------
c1 = C_0805(value="100nF")
c1[1] += vcc
c1[2] += gnd

ERC()
