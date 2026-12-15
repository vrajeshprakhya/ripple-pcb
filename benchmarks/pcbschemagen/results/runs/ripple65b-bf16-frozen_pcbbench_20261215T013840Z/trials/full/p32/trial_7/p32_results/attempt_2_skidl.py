from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vdd      = Net("VDD")
gnd      = Net("GND")
sclk     = Net("SCLK")
mosi     = Net("MOSI")
cs       = Net("CS")
vref     = Net("VREF")
vout     = Net("VOUT")
dac_out  = Net("DAC_OUT")
filt_out = Net("FILT_OUT")
fb       = Net("FB")

# ------------------------------------------------------------------
# Part templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# MCP4921 - 12-bit SPI DAC
#   pin1 Vdd, pin2 CS, pin3 SCK, pin4 SDI(MOSI), pin5 LDAC,
#   pin6 Vref, pin7 Vss, pin8 Vout
# ------------------------------------------------------------------
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd          # Vdd
u1[2] += cs           # CS (active low)
u1[3] += sclk         # SCK
u1[4] += mosi         # SDI / MOSI
u1[5] += gnd          # LDAC tied low -> immediate update
u1[6] += vref         # Vref
u1[7] += gnd          # Vss
u1[8] += dac_out      # DAC analog output

# ------------------------------------------------------------------
# OPA328 - non-inverting output buffer (gain = 1 + Rf/Rg ~ 1.01)
#   pin1 OUT, pin2 V-, pin3 +IN, pin4 -IN, pin5 V+
# ------------------------------------------------------------------
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[1] += vout         # OUT -> VOUT
u2[2] += gnd          # V-
u2[3] += filt_out     # +IN  (RC-filtered DAC output)
u2[4] += fb           # -IN  (feedback node, distinct net)
u2[5] += vdd          # V+

# ------------------------------------------------------------------
# RC output filter:  R = 1k, C = 100nF  (fc ~ 1.6 kHz)
# ------------------------------------------------------------------
r_filt = R_0805(value="1k")
r_filt[1] += dac_out
r_filt[2] += filt_out

c_filt = C_0805(value="100nF")
c_filt[1] += filt_out
c_filt[2] += gnd

# ------------------------------------------------------------------
# Feedback network for non-inverting buffer:  Rf = 1k, Rg = 100k
#   gain = 1 + Rf/Rg = 1.01
# ------------------------------------------------------------------
r_f = R_0805(value="1k")
r_f[1] += vout
r_f[2] += fb

r_g = R_0805(value="100k")
r_g[1] += fb
r_g[2] += gnd

# ------------------------------------------------------------------
# Decoupling: 100nF per IC between VDD and GND
# ------------------------------------------------------------------
c_dec1 = C_0805(value="100nF")   # MCP4921 decoupling
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")   # OPA328 decoupling
c_dec2[1] += vdd
c_dec2[2] += gnd

# ------------------------------------------------------------------
# SPI chip-select pull-up (10k to VDD, idle high)
# ------------------------------------------------------------------
r_cs = R_0805(value="10k")
r_cs[1] += vdd
r_cs[2] += cs

ERC()
