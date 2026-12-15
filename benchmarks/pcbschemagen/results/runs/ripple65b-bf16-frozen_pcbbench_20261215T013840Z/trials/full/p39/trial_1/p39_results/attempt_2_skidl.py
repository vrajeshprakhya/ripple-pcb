from skidl import *

# ============================================================
# USB to UART Bridge with ESD Protection
#   CP2102N + TPD4E05U06
# ============================================================

# ---------------- Nets ----------------
vbus   = Net("VBUS")      # USB 5V input
usb_dp = Net("D+")        # USB D+ input
usb_dm = Net("D-")        # USB D- input
gnd    = Net("GND")       # Ground
txd    = Net("TXD")       # UART TX output (3.3V)
rxd    = Net("RXD")       # UART RX input  (3.3V)
vdd33  = Net("VDD_33")    # 3.3V regulated output from CP2102N

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# 0) Passives FIRST (must be defined before use)
# ============================================================

# RSTb pull-up resistor (10k to VDD)
r1 = R_0805(value="10k")

# Decoupling capacitors
c1 = C_0805(value="100nF")   # 100nF on VREGIN
c2 = C_0805(value="100nF")   # 100nF on VDD
c3 = C_0805(value="10uF")    # 10uF bulk on VREGIN

# ============================================================
# 1) USB ESD protection - TPD4E05U06
# ============================================================
tpd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd[1]  += usb_dp          # D1+ protected data line 1+
tpd[2]  += usb_dm          # D1- protected data line 1-
tpd[3]  += gnd             # GND
tpd[4]  += NC              # D2+ (unused)
tpd[5]  += NC              # D2- (unused)
tpd[6]  += NC              # NC
tpd[7]  += NC              # NC
tpd[8]  += gnd             # GND
tpd[9]  += NC              # NC
tpd[10] += NC              # NC

# ============================================================
# 2) USB-to-UART bridge - CP2102N
# ============================================================
u1 = Part("test", "CP2102N", footprint="test:CP2102N")

u1[1]  += NC               # DCD
u1[2]  += NC               # RI/CLK
u1[3]  += gnd              # GND
u1[4]  += tpd[1]           # D+ (from ESD-protected USB D+)
u1[5]  += tpd[2]           # D- (from ESD-protected USB D-)
u1[6]  += vdd33            # VDD (3.3V regulated output / I/O supply)
u1[7]  += vbus             # VREGIN (5V input)
u1[8]  += vbus             # VBUS sense
u1[9]  += r1[1]            # RSTb (pull-up to VDD via r1)
u1[10] += NC               # NC
u1[11] += NC               # SUSPENDb
u1[12] += NC               # SUSPEND
u1[13] += NC               # CHREN
u1[14] += NC               # CHR1
u1[15] += NC               # CHR0
u1[16] += NC               # GPIO.3/WAKEUP
u1[17] += NC               # GPIO.2/RS485
u1[18] += NC               # GPIO.1/RXT
u1[19] += NC               # GPIO.0/TXT
u1[20] += NC               # GPIO.6
u1[21] += NC               # GPIO.5
u1[22] += NC               # GPIO.4
u1[23] += NC               # CTS
u1[24] += NC               # RTS
u1[25] += rxd              # RXD (UART receive, 3.3V)
u1[26] += txd              # TXD (UART transmit, 3.3V)
u1[27] += NC               # DSR
u1[28] += NC               # DTR
u1[29] += gnd              # EP (exposed pad to ground)

# ============================================================
# 3) Wire RSTb pull-up resistor
# ============================================================
r1[2] += vdd33             # r1 from RSTb (u1[9]) to VDD_33

# ============================================================
# 4) Wire decoupling capacitors
# ============================================================
# 100nF decoupling on VREGIN (pin 7)
c1[1] += u1[7]
c1[2] += gnd

# 100nF decoupling on VDD (pin 6)
c2[1] += u1[6]
c2[2] += gnd

# Bulk capacitance on VREGIN for USB hot-plug inrush
c3[1] += u1[7]
c3[2] += gnd

# ============================================================
# 5) Reference crystal (CP2102N has internal oscillator;
#    crystal provided for reference / board bring-up)
# ============================================================
x1 = Part("test", "CRYSTAL", value="24MHz", footprint="test:CRYSTAL_0805")
x1[1] += gnd
x1[2] += NC

ERC()
