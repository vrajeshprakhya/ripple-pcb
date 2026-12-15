from skidl import *

# Define Nets
vbus = Net("VBUS")
vdd = Net("VDD")
gnd = Net("GND")
usb_dp = Net("D+")
usb_dm = Net("D-")
txd = Net("TXD")
rxd = Net("RXD")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO Regulator for 3.3V
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vbus
ldo[1] += gnd
ldo[2] += vdd
ldo[4] += vdd

# USB-to-UART Bridge
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u1[7] += vbus    # VREGIN
u1[8] += vbus    # VBUS sense
u1[6] += vdd     # VDD
u1[3] += gnd     # GND
u1[29] += gnd    # EP

# USB Data Lines
u1[4] += usb_dp
u1[5] += usb_dm

# UART Lines
u1[26] += txd
u1[25] += rxd

# Reset Pull-up
rpull = R_0805(value="10k")
rpull[1] += vdd
rpull[2] += u1[9]

# ESD Protection
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[1] += usb_dp
esd[2] += usb_dm
esd[3] += gnd
esd[8] += gnd
# Unused ESD pins
esd[4] += NC
esd[5] += NC
esd[6] += NC
esd[7] += NC
esd[9] += NC
esd[10] += NC

# Decoupling Capacitors
cvbus = C_0805(value="100nF")
cvbus[1] += vbus
cvbus[2] += gnd

cvdd_u1 = C_0805(value="100nF")
cvdd_u1[1] += vdd
cvdd_u1[2] += gnd

cvdd_ldo = C_0805(value="10uF")
cvdd_ldo[1] += vdd
cvdd_ldo[2] += gnd

# Mark unused CP2102N pins as NC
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

ERC()
