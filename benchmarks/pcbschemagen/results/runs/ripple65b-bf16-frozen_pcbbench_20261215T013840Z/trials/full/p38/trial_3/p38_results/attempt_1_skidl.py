from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vdd   = Net("VDD3V3")   # 3.3 V supply
gnd   = Net("GND")      # System ground
txd   = Net("TXD")      # Driver input (logic)
rxd   = Net("RXD")      # Receiver output (logic)
de_re = Net("DE_RE")    # Driver enable / Receiver enable (tied together)
a     = Net("A")        # RS-485 bus non-inverting line (output)
b     = Net("B")        # RS-485 bus inverting line (output)

# ---------------------------------------------------------------
# IC: SP3485 RS-485/RS-422 half-duplex transceiver
# ---------------------------------------------------------------
u1 = Part("test", "SP3485", footprint="test:SP3485")
u1[1] += rxd        # RO  - receiver output
u1[2] += de_re      # ~RE - receiver output enable (active low)
u1[3] += de_re      # DE  - driver output enable (active high)
u1[4] += txd        # DI  - driver input
u1[5] += gnd        # GND
u1[6] += a          # A   - RS-485 bus non-inverting I/O
u1[7] += b          # B   - RS-485 bus inverting I/O
u1[8] += vdd        # VCC - 3.3 V supply

# ---------------------------------------------------------------
# Passive templates
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# Decoupling capacitor: 100nF between VDD3V3 and GND
# ---------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# ---------------------------------------------------------------
# Termination resistor: 120 ohm across A and B
# ---------------------------------------------------------------
r1 = R_0805(value="120")
r1[1] += a
r1[2] += b

# ---------------------------------------------------------------
# Bus biasing resistors: 560 ohm pull-up on A, 560 ohm pull-down on B
# ---------------------------------------------------------------
r2 = R_0805(value="560")   # A -> VDD3V3 (fail-safe bias)
r2[1] += a
r2[2] += vdd

r3 = R_0805(value="560")   # B -> GND (fail-safe bias)
r3[1] += b
r3[2] += gnd

# ---------------------------------------------------------------
# ESD protection: TPD4E05U06 (channel 1 protects A and B)
# ---------------------------------------------------------------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1]  += a        # D1+ - protected data line 1+
u2[2]  += b        # D1- - protected data line 1-
u2[3]  += gnd      # GND
u2[4]  += NC       # D2+ - unused channel
u2[5]  += NC       # D2- - unused channel
u2[6]  += NC       # NC
u2[7]  += NC       # NC
u2[8]  += gnd      # GND
u2[9]  += NC       # NC
u2[10] += NC       # NC

ERC()
