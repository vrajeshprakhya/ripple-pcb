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

# CP2102N USB-to-UART Bridge
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u1[7] += vbus        # VREGIN
u1[8] += vbus        # VBUS sense
u1[6] += vdd         # VDD (3.3V output)
u1[3] += gnd         # GND
u1[29] += gnd        # EP (Exposed Pad)

# USB Data Lines
u1[4] += usb_dp      # D+
u1[5] += usb_dm      # D-

# UART Interface
u1[26] += txd        # TXD
u1[25] += rxd        # RXD

# Reset and Unused Pins
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += u1[9]    # RSTb

u1[1] += NC          # DCD
u1[2] += NC          # RI/CLK
u1[10] += NC         # NC
u1[11] += NC         # SUSPENDb
u1[12] += NC         # SUSPEND
u1[13] += NC         # CHREN
u1[14] += NC         # CHR1
u1[15] += NC         # CHR0
u1[16] += NC         # GPIO.3
u1[17] += NC         # GPIO.2
u1[18] += NC         # GPIO.1
u1[19] += NC         # GPIO.0
u1[20] += NC         # GPIO.6
u1[21] += NC         # GPIO.5
u1[22] += NC         # GPIO.4
u1[23] += NC         # CTS
u1[24] += NC         # RTS
u1[27] += NC         # DSR
u1[28] += NC         # DTR

# ESD Protection TPD4E05U06
# Pins: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 8:GND
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += usb_dp      # D1+ protects D+
u2[2] += usb_dm      # D1- protects D-
u2[3] += gnd
u2[8] += gnd
u2[4] += NC          # D2+ unused
u2[5] += NC          # D2- unused
u2[6] += NC
u2[7] += NC
u2[9] += NC
u2[10] += NC

# Decoupling Capacitors
# VREGIN (5V) decoupling
c_vbus = C_0805(value="10uF")
c_vbus[1] += vbus
c_vbus[2] += gnd

c_vbus_dec = C_0805(value="100nF")
c_vbus_dec[1] += vbus
c_vbus_dec[2] += gnd

# VDD (3.3V) decoupling
c_vdd = C_0805(value="10uF")
c_vdd[1] += vdd
c_vdd[2] += gnd

c_vdd_dec = C_0805(value="100nF")
c_vdd_dec[1] += vdd
c_vdd_dec[2] += gnd

ERC()
