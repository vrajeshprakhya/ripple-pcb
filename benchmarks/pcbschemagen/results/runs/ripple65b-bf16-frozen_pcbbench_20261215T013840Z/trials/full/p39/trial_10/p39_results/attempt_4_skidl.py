from skidl import *

# ============================================================
#  USB to UART Bridge  (CP2102N + TPD4E05U06 ESD protection)
# ============================================================

# ---------------- Nets ----------------
vbus    = Net("VBUS")     # 5V USB bus input (also VREGIN)
usb_dp  = Net("D+")       # USB differential data +
usb_dm  = Net("D-")       # USB differential data -
gnd     = Net("GND")      # Ground
txd     = Net("TXD")      # UART transmit output
rxd     = Net("RXD")      # UART receive output
vdd_3v3 = Net("VDD_3V3")  # CP2102N internal 3.3V regulator output

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- CP2102N (USB-UART bridge) ----------------
u1 = Part("test", "CP2102N", footprint="test:CP2102N")

# Reset pull-up resistor (RSTb active low -> pull to VDD)
r9 = R_0805(value="10k")
vdd_3v3 += r9[1]
u1[9]    += r9[2]

u1[1]  += NC        # DCD        (modem input, unused)
u1[2]  += NC        # RI/CLK     (modem input, unused)
u1[3]  += gnd       # GND
u1[4]  += usb_dp    # D+  (USB data positive)
u1[5]  += usb_dm    # D-  (USB data negative)
u1[6]  += vdd_3v3   # VDD (3.3V from internal regulator)
u1[7]  += vbus      # VREGIN (5V input)
u1[8]  += vbus      # VBUS (USB bus voltage sense)
u1[9]  += r9[2]     # RSTb (active low, pulled up via r9)
u1[10] += NC        # NC
u1[11] += NC        # SUSPENDb
u1[12] += NC        # SUSPEND
u1[13] += NC        # CHREN
u1[14] += NC        # CHR1
u1[15] += NC        # CHR0
u1[16] += NC        # GPIO.3/WAKEUP
u1[17] += NC        # GPIO.2/RS485
u1[18] += NC        # GPIO.1/RXT
u1[19] += NC        # GPIO.0/TXT
u1[20] += NC        # GPIO.6
u1[21] += NC        # GPIO.5
u1[22] += NC        # GPIO.4
u1[23] += NC        # CTS (handshake input, unused)
u1[24] += NC        # RTS (handshake output, unused)
u1[25] += rxd       # RXD (UART receive data input)
u1[26] += txd       # TXD (UART transmit data output)
u1[27] += NC        # DSR
u1[28] += NC        # DTR
u1[29] += gnd       # EP (exposed pad -> GND)

# ---------------- TPD4E05U06 (USB ESD protection) ----------------
# Channel 1 protects D+/D- ; channel 2 left unused (NC)
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1]  += usb_dp    # D1+  (protected USB D+)
u2[2]  += usb_dm    # D1-  (protected USB D-)
u2[3]  += gnd       # GND
u2[4]  += NC        # D2+  (unused channel)
u2[5]  += NC        # D2-  (unused channel)
u2[6]  += NC        # NC
u2[7]  += NC        # NC
u2[8]  += gnd       # GND
u2[9]  += NC        # NC
u2[10] += NC        # NC

# ---------------- Decoupling ----------------
# 100nF high-frequency decoupling on VREGIN / VBUS rail
c1 = C_0805(value="100nF")
c1[1] += vbus
c1[2] += gnd

# 100nF high-frequency decoupling on the internal 3.3V VDD rail
c2 = C_0805(value="100nF")
c2[1] += vdd_3v3
c2[2] += gnd

# 10uF bulk decoupling on the 5V USB input rail
c3 = C_0805(value="10uF")
c3[1] += vbus
c3[2] += gnd

ERC()
