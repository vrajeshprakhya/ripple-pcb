from skidl import *

# ---- Nets ----
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
cs      = Net("CS")
vref    = Net("VREF")
vout    = Net("VOUT")
dac_out = Net("DAC_OUT")
filt    = Net("FILT")

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- MCP4921 12-bit SPI DAC ----
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS (active low)
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI / MOSI
u1[5] += gnd        # LDAC tied low -> immediate update
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
u1[8] += dac_out    # DAC analog output

# ---- OPA328 unity-gain buffer ----
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += vout       # OUT
u2[2] += gnd        # V-
u2[3] += filt       # +IN (filtered DAC output)
u2[4] += vout       # -IN (unity gain feedback)
u2[5] += vdd        # V+

# ---- RC output filter (DAC -> buffer) ----
r1 = R_0805(value="1k")
r1[1] += dac_out
r1[2] += filt

c1 = C_0805(value="100nF")
c1[1] += filt
c1[2] += gnd

# ---- CS pull-up (10k to VDD) ----
r2 = R_0805(value="10k")
r2[1] += vdd
r2[2] += cs

# ---- Decoupling capacitors ----
c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

ERC()
