from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
vref = Net("VREF")
vout = Net("VOUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCP4921 DAC ---
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd        # Vdd
u1[2] += cs         # CS
u1[3] += sclk       # SCK
u1[4] += mosi       # SDI
u1[5] += gnd        # LDAC (immediate update)
u1[6] += vref       # Vref
u1[7] += gnd        # Vss

# DAC Decoupling
c_dac_dec = C_0805(value="100nF")
c_dac_dec[1] += vdd
c_dac_dec[2] += gnd

# CS Pull-up
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# --- RC Filter ---
# DAC Output -> R_filt -> OpAmp +IN
dac_out_net = Net("DAC_OUT")
u1[8] += dac_out_net

r_filt = R_0805(value="1k")
dac_out_net += r_filt[1]

filt_node = Net("FILT_NODE")
r_filt[2] += filt_node

c_filt = C_0805(value="100nF")
filt_node += c_filt[1]
c_filt[2] += gnd

# --- OPA328 Buffer ---
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[5] += vdd        # V+
u2[2] += gnd        # V-
u2[3] += filt_node  # +IN
u2[1] += vout       # OUT
u2[4] += vout       # -IN (Unity Gain Buffer)

# Op-Amp Decoupling
c_opamp_dec = C_0805(value="100nF")
c_opamp_dec[1] += vdd
c_opamp_dec[2] += gnd

ERC()
