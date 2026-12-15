from skidl import *

# ============================================================
# USB to UART Bridge: CP2102N + TPD4E05U06 ESD Protection
# ============================================================

# --- Nets ---
vbus   = Net("VBUS")      # 5V USB bus input
gnd    = Net("GND")       # Ground
vdd33  = Net("VDD_33")    # 3.3V from CP2102N internal regulator (VDD pin)
usb_dp = Net("D+")        # USB differential data +
usb_dm = Net("D-")        # USB differential data -
txd    = Net("TXD")       # UART transmit (bridge output)
rxd    = Net("RXD")       # UART receive (bridge input)

# --- Component templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- USB-to-UART bridge controller ---
u1 = Part("test", "CP2102N", footprint="test:CP2102N")

# Power / ground
u1[7]  += vbus    # VREGIN = 5V input
u1[3]  += gnd     # GND
u1[29] += gnd     # EP (exposed pad) to ground
u1[8]  += vbus    # VBUS sense input (5V)
u1[6]  += vdd33   # VDD = 3.3V regulated output / I/O supply

# USB data lines
u1[4] += usb_dp   # D+
u1[5] += usb_dm   # D-

# UART
u1[26] += txd     # TXD output
u1[25] += rxd     # RXD input

# Reset: active-low, pull up to VDD_33
u1[9]  += vdd33   # RSTb pulled high via resistor (instantiated below)

# Unused pins -> NC
u1[1]  += NC      # DCD
u1[2]  += NC      # RI/CLK
u1[10] += NC      # NC
u1[11] += NC      # SUSPENDb
u1[12] += NC      # SUSPEND
u1[13] += NC      # CHREN
u1[14] += NC      # CHR1
u1[15] += NC      # CHR0
u1[16] += NC      # GPIO.3/WAKEUP
u1[17] += NC      # GPIO.2/RS485
u1[18] += NC      # GPIO.1/RXT
u1[19] += NC      # GPIO.0/TXT
u1[20] += NC      # GPIO.6
u1[21] += NC      # GPIO.5
u1[22] += NC      # GPIO.4
u1[23] += NC      # CTS
u1[24] += NC      # RTS
u1[27] += NC      # DSR
u1[28] += NC      # DTR

# --- ESD protection: TPD4E05U06 ---
# Channel 1 (D1+/D1-) protects USB D+/D-
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += usb_dp   # D1+ -> D+
u2[2] += usb_dm   # D1- -> D-
u2[3] += gnd      # GND
u2[8] += gnd      # GND
# Channel 2 unused, NC pins unused
u2[4]  += NC      # D2+
u2[5]  += NC      # D2-
u2[6]  += NC      # NC
u2[7]  += NC      # NC
u2[9]  += NC      # NC
u2[10] += NC      # NC

# --- Reset pull-up: 10k from VDD_33 to RSTb ---
r1 = R_0805(value="10k")
vdd33 += r1[1]
u1[9] += r1[2]

# --- Decoupling: 100nF + 10uF on VREGIN (5V) and VDD (3.3V) ---
# 100nF on VREGIN
c1 = C_0805(value="100nF")
vbus += c1[1]
gnd  += c1[2]

# 100nF on VDD_33
c2 = C_0805(value="100nF")
vdd33 += c2[1]
gnd   += c2[2]

# 10uF bulk on VREGIN
c3 = C_0805(value="10uF")
vbus += c3[1]
gnd  += c3[2]

# 10uF bulk on VDD_33
c4 = C_0805(value="10uF")
vdd33 += c4[1]
gnd   += c4[2]

ERC()
