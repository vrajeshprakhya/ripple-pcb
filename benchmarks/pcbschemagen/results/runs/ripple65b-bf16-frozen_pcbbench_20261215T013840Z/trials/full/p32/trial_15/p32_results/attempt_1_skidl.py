from skidl import *

# ---------------- Nets ----------------
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
cs      = Net("CS")
vref    = Net("VREF")
vout    = Net("VOUT")
dac_out = Net("DAC_OUT")   # MCP4921 analog output (pre-filter)
buf_in  = Net("BUF_IN")    # OPA328 +IN (post-filter)

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- ICs ----------------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u2 = Part("test", "OPA328",  footprint="test:OPA328")

# ---------------- MCP4921 (12-bit SPI DAC) ----------------
u1[1] += vdd      # Vdd
u1[2] += cs       # CS (active low)
u1[3] += sclk     # SCK
u1[4] += mosi     # SDI
u1[5] += gnd      # LDAC tied to GND -> immediate update
u1[6] += vref     # Vref
u1[7] += gnd      # Vss
u1[8] += dac_out  # DAC analog output

# ---------------- OPA328 (unity-gain buffer) ----------------
u2[1] += vout     # OUT
u2[2] += gnd      # V-
u2[3] += buf_in   # +IN
u2[4] += vout     # -IN tied to OUT -> unity gain
u2[5] += vdd      # V+

# ---------------- RC output filter (DAC -> R -> +IN, C to GND) ----------------
r_f = R_0805(value="1k")
c_f = C_0805(value="100nF")
r_f[1] += dac_out
r_f[2] += buf_in
c_f[1] += buf_in
c_f[2] += gnd

# ---------------- SPI chip-select pull-up ----------------
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

# ---------------- Decoupling capacitors ----------------
c1 = C_0805(value="100nF")   # MCP4921 decoupling
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")   # OPA328 decoupling
c2[1] += vdd
c2[2] += gnd

ERC()
