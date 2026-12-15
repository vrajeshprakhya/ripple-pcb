from skidl import *

# Define nets
vbus = Net("VBUS")
gnd = Net("GND")
vdd = Net("VDD")
usb_dp = Net("D+")
usb_dm = Net("D-")
txd = Net("TXD")
rxd = Net("RXD")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# Power Connections
u1[7] += vbus    # VREGIN
u1[8] += vbus    # VBUS sense
u1[6] += vdd     # VDD (3.3V Regulated Output)
u1[3] += gnd     # GND
u1[29] += gnd    # Exposed Pad

# USB Data and ESD Protection
u1[4] += usb_dp
u1[5] += usb_dm
u2[1] += usb_dp  # D1+
u2[2] += usb_dm  # D1-
u2[3] += gnd
u2[8] += gnd

# UART Interface
u1[26] += txd    # TXD
u1[25] += rxd    # RXD

# Reset Pull-up
r_reset = R_0805(value="10k")
r_reset[1] += vdd
r_reset[2] += u1[9] # RSTb

# Decoupling
c_vregin = C_0805(value="100nF")
c_vregin[1] += vbus
c_vregin[2] += gnd

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

c_bulk = C_0805(value="10uF")
c_bulk[1] += vbus
c_bulk[2] += gnd

# Mark Unused Pins as NC
# CP2102N: 1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 28
u1[1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 28] += NC

# TPD4E05U06: 4, 5, 6, 7, 9, 10
u2[4, 5, 6, 7, 9, 10] += NC

ERC()
