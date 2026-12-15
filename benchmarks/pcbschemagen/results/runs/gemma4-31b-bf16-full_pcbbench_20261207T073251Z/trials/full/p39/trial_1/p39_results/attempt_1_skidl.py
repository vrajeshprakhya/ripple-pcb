from skidl import *

# Define Nets
vbus = Net("VBUS")
gnd = Net("GND")
vdd = Net("VDD")
usb_dp = Net("USB_DP")
usb_dm = Net("USB_DM")
txd = Net("TXD")
rxd = Net("RXD")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# Power Connections
u1[7] += vbus    # VREGIN
u1[8] += vbus    # VBUS sense
u1[6] += vdd     # VDD (3.3V output)
u1[3] += gnd     # GND
u1[29] += gnd    # EP (Exposed Pad)

# Decoupling
cvdd = C_0805(value="100nF")
cvdd[1] += vdd
cvdd[2] += gnd

cvbus = C_0805(value="100nF")
cvbus[1] += vbus
cvbus[2] += gnd

# USB Data Path with ESD Protection
# USB Connector -> ESD -> CP2102N
usb_dp += u2[1] # D1+
u2[1] += u1[4]   # D+

usb_dm += u2[2] # D1-
u2[2] += u1[5]   # D-

u2[3] += gnd     # GND
u2[8] += gnd     # GND

# UART Interface
u1[26] += txd    # TXD
u1[25] += rxd    # RXD

# Reset Pull-up
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += u1[9] # RSTb

# Mark Unused Pins as NC
u1[1] += NC      # DCD
u1[2] += NC      # RI/CLK
u1[10] += NC     # NC
u1[11] += NC     # SUSPENDb
u1[12] += NC     # SUSPEND
u1[13] += NC     # CHREN
u1[14] += NC     # CHR1
u1[15] += NC     # CHR0
u1[16] += NC     # GPIO.3
u1[17] += NC     # GPIO.2
u1[18] += NC     # GPIO.1
u1[19] += NC     # GPIO.0
u1[20] += NC     # GPIO.6
u1[21] += NC     # GPIO.5
u1[22] += NC     # GPIO.4
u1[23] += NC     # CTS
u1[24] += NC     # RTS
u1[27] += NC     # DSR
u1[28] += NC     # DTR

# ESD Protection unused channels
u2[4] += NC      # D2+
u2[5] += NC      # D2-
u2[6] += NC      # NC
u2[7] += NC      # NC
u2[9] += NC      # NC
u2[10] += NC     # NC

ERC()
