from skidl import *

# ============================================================
# Nets
# ============================================================
vbus  = Net("VBUS")      # 5V USB bus input
dp    = Net("D+")        # USB D+ input
dm    = Net("D-")        # USB D- input
gnd   = Net("GND")       # Ground
txd   = Net("TXD")       # UART TX output (3.3V)
rxd   = Net("RXD")       # UART RX input (3.3V)
vdd33 = Net("VDD33")     # 3.3V output from CP2102N internal regulator

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# RSTb pull-up resistor (10k to 3.3V) -- defined BEFORE u1
# ============================================================
r1 = R_0805(value="10k")
r1[2] += vdd33

# ============================================================
# USB ESD protection: TPD4E05U06
#   D1+/D1- protect USB data lines; D2+/D2- unused
# ============================================================
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1]  += dp          # D1+ -> USB D+
esd1[2]  += dm          # D1- -> USB D-
esd1[3]  += gnd         # GND
esd1[4]  += NC          # D2+ unused
esd1[5]  += NC          # D2- unused
esd1[6]  += NC
esd1[7]  += NC
esd1[8]  += gnd         # GND
esd1[9]  += NC
esd1[10] += NC

# ============================================================
# CP2102N USB-to-UART bridge
# ============================================================
u1 = Part("test", "CP2102N", footprint="test:CP2102N")

u1[1]  += NC            # DCD
u1[2]  += NC            # RI/CLK
u1[3]  += gnd           # GND
u1[4]  += esd1[1]       # D+ (protected)
u1[5]  += esd1[2]       # D- (protected)
u1[6]  += vdd33         # VDD = 3.3V regulated output
u1[7]  += vbus          # VREGIN (3.0-5.25V)
u1[8]  += vbus          # VBUS sense (5V)
u1[9]  += r1[1]         # RSTb -> pull-up resistor
u1[10] += NC            # NC
u1[11] += NC            # SUSPENDb
u1[12] += NC            # SUSPEND
u1[13] += NC            # CHREN
u1[14] += NC            # CHR1
u1[15] += NC            # CHR0
u1[16] += NC            # GPIO.3/WAKEUP
u1[17] += NC            # GPIO.2/RS485
u1[18] += NC            # GPIO.1/RXT
u1[19] += NC            # GPIO.0/TXT
u1[20] += NC            # GPIO.6
u1[21] += NC            # GPIO.5
u1[22] += NC            # GPIO.4
u1[23] += NC            # CTS
u1[24] += NC            # RTS
u1[25] += rxd           # RXD
u1[26] += txd           # TXD
u1[27] += NC            # DSR
u1[28] += NC            # DTR
u1[29] += gnd           # EP (exposed pad) -> GND

# ============================================================
# Decoupling capacitors
# ============================================================
# 100nF decoupling on VREGIN (5V)
c1 = C_0805(value="100nF")
c1[1] += vbus
c1[2] += gnd

# 100nF decoupling on VDD (3.3V)
c2 = C_0805(value="100nF")
c2[1] += vdd33
c2[2] += gnd

# 10uF bulk capacitance on VREGIN
c3 = C_0805(value="10uF")
c3[1] += vbus
c3[2] += gnd

ERC()
