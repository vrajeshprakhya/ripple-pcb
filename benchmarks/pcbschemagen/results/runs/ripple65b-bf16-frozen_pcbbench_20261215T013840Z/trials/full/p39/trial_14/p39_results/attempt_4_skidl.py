from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus   = Net("VBUS")       # 5 V USB bus input
usb_dp = Net("USB_DP")     # USB D+ (protected)
usb_dm = Net("USB_DM")     # USB D- (protected)
gnd    = Net("GND")        # Ground
txd    = Net("TXD")        # UART TX output
rxd    = Net("RXD")        # UART RX output
vdd    = Net("VDD")        # 3.3 V regulated output from CP2102N

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# RSTb pull-up resistor (10k to VDD) -- defined BEFORE first use
# ------------------------------------------------------------------
r1 = R_0805(value="10k")
vdd += r1[1]
# r1[2] connects to u1[9] (RSTb) below

# ------------------------------------------------------------------
# CP2102N - USB to UART bridge
# ------------------------------------------------------------------
u1 = Part("test", "CP2102N", footprint="test:CP2102N")

# Power
u1[3]  += gnd              # GND
u1[6]  += vdd              # VDD (3.3V regulated output)
u1[7]  += vbus             # VREGIN (5V input)
u1[8]  += vbus             # VBUS sense (5V)
u1[29] += gnd              # EP (exposed pad)

# USB data lines (through ESD protection downstream)
u1[4]  += usb_dp           # D+
u1[5]  += usb_dm           # D-

# UART
u1[25] += rxd              # RXD
u1[26] += txd              # TXD

# Reset pull-up
u1[9]  += r1[2]            # RSTb

# Unused pins -> NC
for p in [1, 2, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22,
          23, 24, 27, 28]:
    u1[p] += NC

# ------------------------------------------------------------------
# TPD4E05U06 - USB ESD protection (D1+/D1- channel)
# ------------------------------------------------------------------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

u2[1] += usb_dp            # D1+
u2[2] += usb_dm            # D1-
u2[3] += gnd               # GND
u2[8] += gnd               # GND

# Unused: second channel and NC pins
for p in [4, 5, 6, 7, 9, 10]:
    u2[p] += NC

# ------------------------------------------------------------------
# Decoupling: 100nF on every IC supply pin pair
# ------------------------------------------------------------------
c1 = C_0805(value="100nF") # CP2102N VDD decoupling
c1[1] += vdd
c1[2] += gnd

# 100nF + 10uF on VBUS (5V input rail)
c2 = C_0805(value="100nF")
c2[1] += vbus
c2[2] += gnd

c3 = C_0805(value="10uF")
c3[1] += vbus
c3[2] += gnd

ERC()
