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
u_cp2102n = Part("test", "CP2102N", footprint="test:CP2102N")
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# Power Connections
u_cp2102n[7] += vbus    # VREGIN
u_cp2102n[8] += vbus    # VBUS sense
u_cp2102n[6] += vdd     # VDD (3.3V output)
u_cp2102n[3] += gnd     # GND
u_cp2102n[29] += gnd    # EP

# Decoupling
c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

c_vbus = C_0805(value="10uF")
c_vbus[1] += vbus
c_vbus[2] += gnd

# USB Data Path with ESD Protection
usb_dp += u_esd[1]      # D1+
u_esd[1] += u_cp2102n[4] # D+

usb_dm += u_esd[2]      # D1-
u_esd[2] += u_cp2102n[5] # D-

u_esd[3] += gnd
u_esd[8] += gnd
u_esd[4] += NC
u_esd[5] += NC
u_esd[6] += NC
u_esd[7] += NC
u_esd[9] += NC
u_esd[10] += NC

# UART Interface
u_cp2102n[26] += txd    # TXD
u_cp2102n[25] += rxd    # RXD

# Reset Pull-up
r_reset = R_0805(value="10k")
r_reset[1] += vdd
r_reset[2] += u_cp2102n[9] # RSTb

# Unused Pins
u_cp2102n[1] += NC      # DCD
u_cp2102n[2] += NC      # RI/CLK
u_cp2102n[10] += NC     # NC
u_cp2102n[11] += NC     # SUSPENDb
u_cp2102n[12] += NC     # SUSPEND
u_cp2102n[13] += NC     # CHREN
u_cp2102n[14] += NC     # CHR1
u_cp2102n[15] += NC     # CHR0
u_cp2102n[16] += NC     # GPIO.3
u_cp2102n[17] += NC     # GPIO.2
u_cp2102n[18] += NC     # GPIO.1
u_cp2102n[19] += NC     # GPIO.0
u_cp2102n[20] += NC     # GPIO.6
u_cp2102n[21] += NC     # GPIO.5
u_cp2102n[22] += NC     # GPIO.4
u_cp2102n[23] += NC     # CTS
u_cp2102n[24] += NC     # RTS
u_cp2102n[27] += NC     # DSR
u_cp2102n[28] += NC     # DTR

ERC()
