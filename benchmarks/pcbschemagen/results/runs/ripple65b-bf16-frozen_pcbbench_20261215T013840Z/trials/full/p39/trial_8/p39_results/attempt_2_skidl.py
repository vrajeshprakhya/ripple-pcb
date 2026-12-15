from skidl import *

# Nets
vin = Net("VBUS")          # 5V USB bus
dp = Net("D+")             # USB data positive
dm = Net("D-")             # USB data negative
gnd = Net("GND")           # Ground
txd = Net("TXD")           # UART transmit output
rxd = Net("RXD")           # UART receive input
vdd_3v3 = Net("VDD_3V3")   # 3.3V regulated output from CP2102N

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# --- CP2102N connections ---
u1[3] += gnd               # GND
u1[4] += dp                # D+
u1[5] += dm                # D-
u1[6] += vdd_3v3           # VDD (3.3V output)
u1[7] += vin               # VREGIN (5V input)
u1[8] += vin               # VBUS sense
u1[25] += rxd              # RXD (UART input)
u1[26] += txd              # TXD (UART output)
u1[29] += gnd              # EP (exposed pad)

# Unused pins on CP2102N -> NC
u1[1] += NC
u1[2] += NC
u1[10] += NC
u1[11] += NC
u1[12] += NC
u1[13] += NC
u1[14] += NC
u1[15] += NC
u1[16] += NC
u1[17] += NC
u1[18] += NC
u1[19] += NC
u1[20] += NC
u1[21] += NC
u1[22] += NC
u1[23] += NC
u1[24] += NC
u1[27] += NC
u1[28] += NC

# --- TPD4E05U06 connections ---
u2[1] += dp                # D1+ -> USB D+
u2[2] += dm                # D1- -> USB D-
u2[3] += gnd               # GND
u2[8] += gnd               # GND

# Unused pins on TPD4E05U06 -> NC
u2[4] += NC
u2[5] += NC
u2[6] += NC
u2[7] += NC
u2[9] += NC
u2[10] += NC

# --- Decoupling ---
c1 = C_0805(value="100nF") # VDD decoupling
c1[1] += vdd_3v3
c1[2] += gnd

c2 = C_0805(value="10uF")  # VREGIN bulk capacitor
c2[1] += vin
c2[2] += gnd

# --- RSTb pull-up ---
r1 = R_0805(value="10k")
r1[1] += vdd_3v3
r1[2] += u1[9]             # RSTb

ERC()
