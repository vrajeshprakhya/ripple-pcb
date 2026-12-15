from skidl import *

# ---------- Nets ----------
txd   = Net("TXD")     # MCU transmit to transceiver (logic input)
rxd   = Net("RXD")     # Transceiver receive from bus to MCU (logic output)
canh  = Net("CANH")    # CAN high bus line
canl  = Net("CANL")    # CAN low bus line
vcc   = Net("VCC")     # 3.3V supply
gnd   = Net("GND")     # Ground
vref  = Net("VREF")    # VCC/2 reference output from transceiver

# ---------- IC: SN65HVD230 CAN transceiver ----------
u1 = Part("test", "SN65HVD230", footprint="test:SN65HVD230")
u1[1] += txd           # D  - CAN transmit data input (TXD from controller)
u1[2] += gnd           # GND
u1[3] += vcc           # VCC - 3.3V supply
u1[4] += rxd           # R  - CAN receive data output (RXD to controller)
u1[5] += vref          # VREF - VCC/2 reference output
u1[6] += canl          # CANL - CAN bus low line
u1[7] += canh          # CANH - CAN bus high line
u1[8] += gnd           # RS  - tied to GND => high-speed mode

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- 120 ohm CAN termination between CANH and CANL ----------
r_term = R_0805(value="120")
canh += r_term[1]
canl += r_term[2]

# ---------- 100nF decoupling capacitor on VCC to GND ----------
c_dec = C_0805(value="100nF")
c_dec[1] += vcc
c_dec[2] += gnd

# ---------- 100nF capacitor at VREF to GND (stable internal reference) ----------
c_vref = C_0805(value="100nF")
c_vref[1] += vref
c_vref[2] += gnd

ERC()
