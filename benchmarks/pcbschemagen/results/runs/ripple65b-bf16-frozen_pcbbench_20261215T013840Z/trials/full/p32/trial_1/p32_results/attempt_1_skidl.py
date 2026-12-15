from skidl import *

# ---- Nets ----
vdd    = Net("VDD")
gnd    = Net("GND")
sclk   = Net("SCLK")
mosi   = Net("MOSI")
cs     = Net("CS")
vref   = Net("VREF")
vout   = Net("VOUT")
dac_out = Net("DAC_OUT")
filt   = Net("FILT")

# ---- ICs ----
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u2 = Part("test", "OPA328",  footprint="test:OPA328")

# ---- Passive templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- Passives ----
r1    = R_0805(value="1k")     # RC anti-alias filter resistor
r_cs  = R_0805(value="10k")    # CS pull-up
c1    = C_0805(value="100nF")  # RC anti-alias filter capacitor
c2    = C_0805(value="100nF")  # MCP4921 decoupling
c3    = C_0805(value="100nF")  # OPA328 decoupling

# ---- MCP4921 connections ----
u1[1] += vdd      # Vdd
u1[2] += cs       # CS
u1[3] += sclk     # SCK
u1[4] += mosi     # SDI / MOSI
u1[5] += gnd      # LDAC tied to GND (immediate update)
u1[6] += vref     # Vref
u1[7] += gnd      # Vss
u1[8] += dac_out  # DAC analog output

# ---- OPA328 connections (unity-gain voltage follower) ----
u2[1] += vout     # OUT -> VOUT
u2[2] += gnd      # V-
u2[3] += filt     # +IN <- filtered DAC output
u2[4] += vout     # -IN <- OUT (feedback)
u2[5] += vdd      # V+

# ---- RC anti-alias filter: DAC_OUT -> R1 -> FILT -> C1 -> GND ----
dac_out += r1[1]
r1[2]   += filt
filt    += c1[1]
c1[2]   += gnd

# ---- SPI CS pull-up ----
vdd += r_cs[1]
cs  += r_cs[2]

# ---- Decoupling capacitors ----
c2[1] += vdd
c2[2] += gnd
c3[1] += vdd
c3[2] += gnd

ERC()
