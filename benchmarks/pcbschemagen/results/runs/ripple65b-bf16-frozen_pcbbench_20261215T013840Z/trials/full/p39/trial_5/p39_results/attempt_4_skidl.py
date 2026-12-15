from skidl import *

# ============================================================
# USB-to-UART Bridge: CP2102N + TPD4E05U06 ESD Protection
# ============================================================

# ---------- Nets ----------
vbus    = Net("VBUS")     # 5 V USB bus input
dp      = Net("D+")       # USB differential data +
dm      = Net("D-")       # USB differential data -
gnd     = Net("GND")      # Ground
txd     = Net("TXD")      # UART TX output (3.3 V)
rxd     = Net("RXD")      # UART RX input  (3.3 V)
vdd_3v3 = Net("VDD_3V3")  # 3.3 V regulated by CP2102N

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- RSTb pull-up (10k to VDD) ----------
r1 = R_0805(value="10k")
r1[1] += vdd_3v3
# r1[2] connects to u1[9] below

# ---------- USB ESD protection: TPD4E05U06 ----------
tpd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
tpd[1]  += dp      # D1+ protected USB data line
tpd[2]  += dm      # D1- protected USB data line
tpd[3]  += gnd     # GND
tpd[4]  += NC      # D2+ unused
tpd[5]  += NC      # D2- unused
tpd[6]  += NC      # NC
tpd[7]  += NC      # NC
tpd[8]  += gnd     # GND
tpd[9]  += NC      # NC
tpd[10] += NC      # NC

# ---------- CP2102N USB-to-UART bridge ----------
u1 = Part("test", "CP2102N", footprint="test:CP2102N")
u1[1]  += NC       # DCD
u1[2]  += NC       # RI/CLK
u1[3]  += gnd      # GND
u1[4]  += dp       # USB D+
u1[5]  += dm       # USB D-
u1[6]  += vdd_3v3  # VDD (3.3 V regulated output / I/O supply)
u1[7]  += vbus     # VREGIN (3.0 V to 5.25 V input)
u1[8]  += vbus     # VBUS sense input
u1[9]  += r1[2]    # RSTb (active low, pulled up to VDD)
u1[10] += NC       # NC
u1[11] += NC       # SUSPENDb
u1[12] += NC       # SUSPEND
u1[13] += NC       # CHREN
u1[14] += NC       # CHR1
u1[15] += NC       # CHR0
u1[16] += NC       # GPIO.3 / WAKEUP
u1[17] += NC       # GPIO.2 / RS485
u1[18] += NC       # GPIO.1 / RXT
u1[19] += NC       # GPIO.0 / TXT
u1[20] += NC       # GPIO.6
u1[21] += NC       # GPIO.5
u1[22] += NC       # GPIO.4
u1[23] += NC       # CTS
u1[24] += NC       # RTS
u1[25] += rxd      # RXD (UART receive)
u1[26] += txd      # TXD (UART transmit)
u1[27] += NC       # DSR
u1[28] += NC       # DTR
u1[29] += gnd      # EP (exposed pad)

# ---------- Decoupling capacitors ----------
# 100 nF on the regulated 3.3 V rail
c1 = C_0805(value="100nF")
c1[1] += vdd_3v3
c1[2] += gnd

# 100 nF on the 5 V VBUS / VREGIN rail
c2 = C_0805(value="100nF")
c2[1] += vbus
c2[2] += gnd

# 10 uF bulk on the 5 V VBUS / VREGIN rail
c3 = C_0805(value="10uF")
c3[1] += vbus
c3[2] += gnd

ERC()
