from skidl import *

# ---------------- Nets ----------------
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")

# ---------------- ICs ----------------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u2 = Part("test", "OPA328",  footprint="test:OPA328")

# MCP4921 pinout: 1=Vdd 2=CS 3=SCK 4=SDI 5=LDAC 6=Vref 7=Vss 8=Vout
u1[1] += vdd          # VDD
u1[2] += cs           # CS (active low)
u1[3] += sclk         # SCK
u1[4] += mosi         # SDI / MOSI
u1[5] += gnd          # LDAC tied low -> immediate update
u1[6] += vref         # VREF
u1[7] += gnd          # Vss
u1[8] += u2[3]        # DAC analog out -> op-amp +IN

# OPA328 pinout: 1=OUT 2=V- 3=+IN 4=-IN 5=V+
u2[5] += vdd          # V+
u2[2] += gnd          # V-
u2[3] += u1[8]        # +IN from DAC
u2[4] += u2[1]        # -IN tied to OUT -> unity-gain buffer

# ---------------- Passives ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# RC output filter after buffer: OUT -> 1k -> VOUT, 100nF from VOUT to GND
r_out = R_0805(value="1k")
c_out = C_0805(value="100nF")
u2[1] += r_out[1]
r_out[2] += vout
c_out[1] += vout
c_out[2] += gnd

# CS pull-up (10k) keeps DAC deselected when SPI master is idle
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ---------------- Decoupling (100nF per IC) ----------------
c1 = C_0805(value="100nF")   # MCP4921 decoupling
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")   # OPA328 decoupling
c2[1] += vdd
c2[2] += gnd

ERC()
