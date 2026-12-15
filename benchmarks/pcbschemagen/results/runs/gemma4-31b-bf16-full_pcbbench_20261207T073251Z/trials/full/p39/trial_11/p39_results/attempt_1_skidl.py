from skidl import *

# Define Nets
vbus = Net("VBUS")
gnd = Net("GND")
usb_dp = Net("D+")
usb_dm = Net("D-")
vdd = Net("VDD") # 3.3V output from CP2102N
txd = Net("TXD")
rxd = Net("RXD")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# USB ESD Protection
# D1+ and D1- are used for USB DP/DM
u2[1] += usb_dp
u2[2] += usb_dm
u2[3] += gnd
u2[8] += gnd
# Mark other ESD pins NC (only if they exist)
u2[4] += NC
u2[5] += NC
u2[6] += NC
u2[7] += NC
u2[9] += NC
u2[10] += NC

# CP2102N Connections
u1[7] += vbus      # VREGIN
u1[8] += vbus      # VBUS sense
u1[6] += vdd       # VDD (3.3V Regulated Output)
u1[3] += gnd       # GND
u1[29] += gnd      # EP (Exposed Pad)

u1[4] += usb_dp    # D+
u1[5] += usb_dm    # D-

u1[26] += txd      # TXD
u1[25] += rxd      # RXD

# Reset pull-up
r_rst = R_0805(value="10k")
u1[9] += r_rst[1]
r_rst[2] += vdd

# Decoupling Capacitors
c_vregin = C_0805(value="100nF")
c_vregin[1] += vbus
c_vregin[2] += gnd

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

# Bulk Capacitors
c_bulk_vbus = C_0805(value="10uF")
c_bulk_vbus[1] += vbus
c_bulk_vbus[2] += gnd

c_bulk_vdd = C_0805(value="10uF")
c_bulk_vdd[1] += vdd
c_bulk_vdd[2] += gnd

# Mark unused CP2102N pins as NC
# Pins: 1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 28
u1[1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 28] += NC

ERC()
