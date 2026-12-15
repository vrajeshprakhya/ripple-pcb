from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd     = Net("VDD")
gnd     = Net("GND")
sclk    = Net("SCLK")
mosi    = Net("MOSI")
cs      = Net("CS")
vref    = Net("VREF")
vout    = Net("VOUT")
dac_out = Net("DAC_OUT")   # internal: MCP4921 analog output
buf_out = Net("BUF_OUT")   # internal: OPA328 output / feedback node

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# ICs
# ------------------------------------------------------------------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u2 = Part("test", "OPA328",  footprint="test:OPA328")

# ------------------------------------------------------------------
# MCP4921 – 12-bit SPI DAC
# ------------------------------------------------------------------
u1[1] += vdd        # Vdd  (pin 1)
u1[2] += cs         # CS   (pin 2, active low)
u1[3] += sclk       # SCK  (pin 3)
u1[4] += mosi       # SDI  (pin 4, MOSI)
u1[5] += gnd        # LDAC (pin 5) tied low -> immediate update on CS rising edge
u1[6] += vref       # Vref (pin 6)
u1[7] += gnd        # Vss  (pin 7)
u1[8] += dac_out    # Vout (pin 8, analog DAC output)

# ------------------------------------------------------------------
# OPA328 – unity-gain output buffer
# ------------------------------------------------------------------
u2[5] += vdd        # V+   (pin 5)
u2[2] += gnd        # V-   (pin 2)
u2[3] += dac_out    # +IN  (pin 3) <- DAC output
u2[4] += buf_out    # -IN  (pin 4) <- feedback from output
u2[1] += buf_out    # OUT  (pin 1)

# ------------------------------------------------------------------
# CS pull-up (10k to VDD, keeps DAC inactive when SPI master idle)
# ------------------------------------------------------------------
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs  += r_cs[2]

# ------------------------------------------------------------------
# Decoupling capacitors (100nF) – one per IC, VDD to GND
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")   # MCP4921 decoupling
c1[1] += u1[1]               # VDD of DAC
c1[2] += u1[7]               # GND of DAC

c2 = C_0805(value="100nF")   # OPA328 decoupling
c2[1] += u2[5]               # V+ of op-amp
c2[2] += u2[2]               # V- of op-amp

# ------------------------------------------------------------------
# RC output filter (post-buffer low-pass)
# ------------------------------------------------------------------
r_f = R_0805(value="1k")
buf_out += r_f[1]            # series resistor from buffer output
r_f[2]   += vout             # to VOUT node

c_f = C_0805(value="100nF")
c_f[1] += vout               # filter cap from VOUT ...
c_f[2] += gnd                # ... to GND

ERC()
