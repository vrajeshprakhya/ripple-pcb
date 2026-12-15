from skidl import *

# ---- Nets ----
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")
dac_out = Net("DAC_OUT")
filt    = Net("FILT")

# ---- Templates for passives ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- MCP4921: 12-bit SPI DAC ----
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd          # Vdd
u1[2] += cs           # CS (active low)
u1[3] += sclk         # SCK
u1[4] += mosi         # SDI / MOSI
u1[5] += gnd          # LDAC tied low for immediate update
u1[6] += vref         # Vref
u1[7] += gnd          # Vss
u1[8] += dac_out      # DAC analog output

# ---- SPI chip-select pull-up (10k to VDD) ----
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ---- RC output filter: 1k series + 100nF to GND ----
r_filt = R_0805(value="1k")
c_filt = C_0805(value="100nF")
dac_out += r_filt[1]
r_filt[2] += filt
filt += c_filt[1]
c_filt[2] += gnd

# ---- OPA328: unity-gain buffer ----
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += vout         # OUT -> VOUT
u2[2] += gnd          # V-
u2[3] += filt         # +IN from RC-filtered DAC output
u2[4] += vout         # -IN tied to OUT (unity gain)
u2[5] += vdd          # V+

# ---- Decoupling capacitors (100nF) on each IC ----
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd          # MCP4921 decoupling

c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd          # OPA328 decoupling

ERC()
