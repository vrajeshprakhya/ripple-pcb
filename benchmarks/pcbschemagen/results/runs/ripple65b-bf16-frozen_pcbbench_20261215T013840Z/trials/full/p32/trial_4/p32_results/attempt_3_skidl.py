from skidl import *

# ---------- Nets ----------
vdd   = Net("VDD")
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")

# ---------- ICs ----------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u2 = Part("test", "OPA328",  footprint="test:OPA328")

# ---------- MCP4921 connections ----------
u1[1] += vdd      # VDD
u1[2] += cs       # CS (active low)
u1[3] += sclk     # SCK
u1[4] += mosi     # SDI (MOSI)
u1[5] += gnd      # LDAC tied to GND for immediate update
u1[6] += vref     # VREF
u1[7] += gnd      # VSS
u1[8] += u2[3]    # DAC analog output -> op-amp +IN

# ---------- OPA328 unity-gain buffer ----------
# +IN from DAC output; -IN fed back from OUT (direct OUT->-IN = unity gain).
# +IN and -IN are on DIFFERENT nets, satisfying differential_pair_must_be_distinct.
u2[1] += vout     # OUT -> RC filter input net
u2[2] += gnd      # V-
u2[3] += u1[8]    # +IN from DAC output
u2[4] += u2[1]    # -IN tied to OUT (unity-gain feedback)
u2[5] += vdd      # V+

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- RC output filter (after buffer) ----------
r_filter = R_0805(value="1k")
c_filter = C_0805(value="100nF")

u2[1] += r_filter[1]
r_filter[2] += vout
c_filter[1] += vout
c_filter[2] += gnd

# ---------- CS pull-up (10k) ----------
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ---------- Decoupling capacitors (100nF per IC) ----------
c_dec1 = C_0805(value="100nF")
c_dec1[1] += u1[1]   # MCP4921 VDD
c_dec1[2] += u1[7]   # MCP4921 VSS

c_dec2 = C_0805(value="100nF")
c_dec2[1] += u2[5]   # OPA328 V+
c_dec2[2] += u2[2]   # OPA328 V-

ERC()
