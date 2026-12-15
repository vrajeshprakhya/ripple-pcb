from skidl import *

# ---------- Nets ----------
vin   = Net("VIN")      # not used; kept for reference
vdd   = Net("VDD")      # 3.3V supply
gnd   = Net("GND")
sclk  = Net("SCLK")
mosi  = Net("MOSI")
cs    = Net("CS")
vref  = Net("VREF")
vout  = Net("VOUT")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- DAC: MCP4921 ----------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS (active low)
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI
u1[5] += gnd        # LDAC tied low -> immediate update
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
u1[8] += Net("DAC_OUT")  # Vout

# ---------- Op-amp: OPA328 (unity-gain buffer) ----------
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += vout       # OUT
u2[2] += gnd        # V-
u2[3] += u1[8]      # +IN from DAC output
u2[4] += u2[1]      # -IN tied to OUT -> unity gain
u2[5] += vdd        # V+

# ---------- SPI chip-select pull-up (10k) ----------
r_cs = R_0805(value="10k")
vdd  += r_cs[1]
cs   += r_cs[2]

# ---------- Decoupling capacitors (100nF per IC) ----------
c1 = C_0805(value="100nF")   # MCP4921 decoupling
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")   # OPA328 decoupling
c2[1] += vdd
c2[2] += gnd

# ---------- RC output filter ----------
r_f = R_0805(value="1k")
c_f = C_0805(value="100nF")

u2[1] += r_f[1]     # buffer output -> series R
r_f[2] += vout      # R -> VOUT
c_f[1] += r_f[2]    # shunt cap from VOUT node
c_f[2] += gnd

ERC()
