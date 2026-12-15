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
u_cp2102 = Part("test", "CP2102N", footprint="test:CP2102N")
u_esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# Power Connections
u_cp2102[7] += vbus    # VREGIN
u_cp2102[8] += vbus    # VBUS sense
u_cp2102[6] += vdd     # VDD (3.3V output)
u_cp2102[3] += gnd     # GND
u_cp2102[29] += gnd    # EP (Exposed Pad)

# Decoupling
c_vreg = C_0805(value="10uF")
c_vreg[1] += vbus
c_vreg[2] += gnd

c_vdd = C_0805(value="100nF")
c_vdd[1] += vdd
c_vdd[2] += gnd

# Reset Pull-up
r_reset = R_0805(value="10k")
r_reset[1] += vdd
r_reset[2] += u_cp2102[9] # RSTb

# USB Data Path with ESD Protection
usb_dp += u_esd[1]     # D1+
u_esd[1] += u_cp2102[4] # D+

usb_dm += u_esd[2]     # D1-
u_esd[2] += u_cp2102[5] # D-

u_esd[3] += gnd
u_esd[8] += gnd

# UART Interface
u_cp2102[26] += txd    # TXD
u_cp2102[25] += rxd    # RXD

# Mark Unused Pins NC
u_cp2102[1] += NC      # DCD
u_cp2102[2] += NC      # RI/CLK
u_cp2102[10] += NC     # NC
u_cp2102[11] += NC     # SUSPENDb
u_cp2102[12] += NC     # SUSPEND
u_cp2102[13] += NC     # CHREN
u_cp2102[14] += NC     # CHR1
u_cp2102[15] += NC     # CHR0
u_cp2102[16] += NC     # GPIO.3
u_cp2102[17] += NC     # GPIO.2
u_cp2102[18] += NC     # GPIO.1
u_cp2102[19] += NC     # GPIO.0
u_cp2102[20] += NC     # GPIO.6
u_cp2102[21] += NC     # GPIO.5
u_cp2102[22] += NC     # GPIO.4
u_cp2102[23] += NC     # CTS
u_cp2102[24] += NC     # RTS
u_cp2102[27] += NC     # DSR
u_cp2102[28] += NC     # DTR

# TPD4E05U06 Unused Pins
u_esd[4] += NC         # D2+
u_esd[5] += NC         # D2-
u_esd[6] += NC         # NC
u_esd[7] += NC         # NC
u_esd[9] += NC         # NC
u_esd[10] += NC        # NC

ERC()
