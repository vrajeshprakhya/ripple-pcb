from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")

# ---------- RC output filter (instantiated first so nets exist) ----------
r_f = Part("test", "R", value="1k", footprint="test:R_0805")
c_f = Part("test", "C", value="100nF", footprint="test:C_0805")

# ---------- MCP4921 12-bit SPI DAC ----------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS (active low)
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI / MOSI
u1[5] += gnd        # LDAC tied to GND -> immediate update
u1[6] += vref       # Vref
u1[7] += gnd        # Vss

# ---------- OPA328 unity-gain buffer ----------
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[5] += vdd        # V+
u2[2] += gnd        # V-
u2[3] += u1[8]      # +IN <- DAC analog output
u2[4] += vout       # -IN <- feedback from OUT (unity gain)
u2[1] += r_f[1]     # OUT -> series resistor of RC filter

# ---------- RC output filter connections ----------
r_f[2] += vout      # R -> VOUT
c_f[1] += vout      # C from VOUT to GND
c_f[2] += gnd

# ---------- SPI CS pull-up ----------
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
r_cs[1] += vdd
r_cs[2] += cs

# ---------- Decoupling capacitors (100nF per IC) ----------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vdd
c2[2] += gnd

ERC()
