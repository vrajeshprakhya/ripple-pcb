from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vdd  = Net("VDD")
gnd  = Net("GND")

clk  = Net("CLK")
cke  = Net("CKE")
cs   = Net("CS")
ras  = Net("RAS")
cas  = Net("CAS")
we   = Net("WE")
dqm  = Net("DQM")

addr = Net("ADDR")
data = Net("DATA")

# ---------------------------------------------------------------
# SDRAM instance
# ---------------------------------------------------------------
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# ---- Power: VDD (pins 1, 14, 27) and VDDQ (pins 3, 9, 43, 49) ----
u1[1]  += vdd
u1[14] += vdd
u1[27] += vdd
u1[3]  += vdd
u1[9]  += vdd
u1[43] += vdd
u1[49] += vdd

# ---- Ground: VSS (28, 41, 54) and VSSQ (6, 12, 46, 52) ----
u1[28] += gnd
u1[41] += gnd
u1[54] += gnd
u1[6]  += gnd
u1[12] += gnd
u1[46] += gnd
u1[52] += gnd

# ---- Control signals ----
u1[38] += clk    # Clock input
u1[37] += cke    # Clock enable
u1[19] += cs     # Chip select (active low)
u1[18] += ras    # Row address strobe (active low)
u1[17] += cas    # Column address strobe (active low)
u1[16] += we     # Write enable (active low)
u1[15] += dqm    # LDQM (lower byte data mask)
u1[39] += dqm    # UDQM (upper byte data mask)

# ---- Address bus (A0..A12, plus A10/AP) ----
for p in [22, 23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36]:
    u1[p] += addr

# ---- 16-bit data bus (DQ0..DQ15) ----
for p in [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]:
    u1[p] += data

# ---- Unused pins ----
u1[20] += NC     # BS0 (bank select bit 0)
u1[21] += NC     # BS1 (bank select bit 1)
u1[40] += NC     # Internal no-connect

# ---------------------------------------------------------------
# Power decoupling: one 100 nF per VDD/VDDQ pin, returned to GND
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF"); c1[1] += u1[1];  c1[2] += gnd   # VDD  pin 1
c2 = C_0805(value="100nF"); c2[1] += u1[14]; c2[2] += gnd   # VDD  pin 14
c3 = C_0805(value="100nF"); c3[1] += u1[27]; c3[2] += gnd   # VDD  pin 27
c4 = C_0805(value="100nF"); c4[1] += u1[3];  c4[2] += gnd   # VDDQ pin 3
c5 = C_0805(value="100nF"); c5[1] += u1[9];  c5[2] += gnd   # VDDQ pin 9
c6 = C_0805(value="100nF"); c6[1] += u1[43]; c6[2] += gnd   # VDDQ pin 43
c7 = C_0805(value="100nF"); c7[1] += u1[49]; c7[2] += gnd   # VDDQ pin 49

ERC()
