from skidl import *

# ---------------- Nets ----------------
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
cs      = Net("CS")
vref    = Net("VREF")
vout    = Net("VOUT")
dac_out = Net("DAC_OUT")
buf_out = Net("BUF_OUT")

# ---------------- MCP4921: 12-bit SPI DAC ----------------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd  -> +3.3V
u1[2] += cs         # CS   (active low)
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI  (MOSI)
u1[5] += gnd        # LDAC tied low -> immediate update
u1[6] += vref       # Vref (external reference)
u1[7] += gnd        # Vss  -> GND
u1[8] += dac_out    # DAC analog output

# ---------------- OPA328: unity-gain output buffer ----------------
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += buf_out    # OUT
u2[2] += gnd        # V-   -> GND
u2[3] += dac_out    # +IN  <- DAC output
u2[4] += buf_out    # -IN  tied to OUT (unity gain)
u2[5] += vdd        # V+   -> +3.3V

# ---------------- Power decoupling (100nF per IC) ----------------
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vdd
c2[2] += gnd

# ---------------- SPI CS pull-up (10k) ----------------
r1 = Part("test", "R", value="10k", footprint="test:R_0805")
r1[1] += vdd
r1[2] += cs

# ---------------- RC output filter (R = 1k, C = 100nF) ----------------
r2 = Part("test", "R", value="1k", footprint="test:R_0805")
r2[1] += buf_out
r2[2] += vout

c3 = Part("test", "C", value="100nF", footprint="test:C_0805")
c3[1] += vout
c3[2] += gnd

ERC()
