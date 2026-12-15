from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")

# Internal analog node: junction between RC filter and op-amp +IN
buf_in = Net("BUF_IN")

# ---------- Templates for passives ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- U1: MCP4921 12-bit SPI DAC ----------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd          # VDD
u1[2] += cs           # CS (active low)
u1[3] += sclk         # SCK
u1[4] += mosi         # SDI / MOSI
u1[5] += gnd          # LDAC tied low -> immediate update
u1[6] += vref         # VREF
u1[7] += gnd          # VSS
u1[8] += buf_in       # DAC analog output -> RC filter node

# ---------- U2: OPA328 unity-gain output buffer ----------
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += vout         # OUT
u2[2] += gnd          # V-
u2[3] += buf_in       # +IN (filtered DAC output)
u2[4] += vout         # -IN (unity-gain feedback)
u2[5] += vdd          # V+

# ---------- RC output filter ----------
r1 = R_0805(value="1k")
c1 = C_0805(value="100nF")
u1[8] += r1[1]
r1[2] += c1[1]
c1[1] += buf_in       # filter node feeds op-amp +IN
c1[2] += gnd

# ---------- SPI chip-select pull-up ----------
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ---------- Decoupling capacitors (100nF per IC) ----------
c2 = C_0805(value="100nF")
u1[1] += c2[1]
c2[2] += gnd

c3 = C_0805(value="100nF")
u2[5] += c3[1]
c3[2] += gnd

ERC()
