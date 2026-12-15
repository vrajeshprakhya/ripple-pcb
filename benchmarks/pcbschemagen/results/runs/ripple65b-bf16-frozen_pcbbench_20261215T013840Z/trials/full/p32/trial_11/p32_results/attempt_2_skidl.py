from skidl import *

# ---- Nets ----
vdd       = Net("VDD")
gnd       = Net("GND")
sclk      = Net("SCLK")
mosi      = Net("MOSI")
cs        = Net("CS")
vref      = Net("VREF")
vout      = Net("VOUT")
dac_out   = Net("DAC_OUT")
opamp_out = Net("OPAMP_OUT")

# ---- MCP4921: 12-bit SPI DAC ----
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS (active low)
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI / MOSI
u1[5] += gnd        # LDAC tied to GND -> immediate update
u1[6] += vref       # Vref
u1[7] += gnd        # Vss
u1[8] += dac_out    # DAC analog output

# ---- OPA328: unity-gain output buffer ----
# +IN <- DAC output ; -IN <- feedback from OUT (distinct nets)
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += opamp_out  # OUT
u2[2] += gnd        # V-
u2[3] += dac_out    # +IN (signal in from DAC)
u2[4] += opamp_out  # -IN (feedback from OUT -> unity gain)
u2[5] += vdd        # V+

# ---- RC output low-pass filter (OPA328 OUT -> R -> C -> GND, VOUT at junction) ----
r_f = Part("test", "R", value="1k", footprint="test:R_0805")
c_f = Part("test", "C", value="100nF", footprint="test:C_0805")
opamp_out += r_f[1]
r_f[2] += c_f[1]
c_f[1] += vout
c_f[2] += gnd

# ---- SPI chip-select pull-up (10k to VDD) ----
r_cs = Part("test", "R", value="10k", footprint="test:R_0805")
vdd += r_cs[1]
cs  += r_cs[2]

# ---- Decoupling: 100nF between VDD and GND for each IC ----
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vdd
c2[2] += gnd

ERC()
