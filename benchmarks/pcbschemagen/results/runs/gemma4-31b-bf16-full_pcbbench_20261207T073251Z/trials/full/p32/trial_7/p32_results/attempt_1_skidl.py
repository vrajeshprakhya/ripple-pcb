from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
vref = Net("VREF")
vout = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# --- MCP4921 DAC ---
u1 = Part("test", "MCP4921", footprint="test:MCP4921")
u1[1] += vdd      # Vdd
u1[2] += cs       # CS
u1[3] += sclk     # SCK
u1[4] += mosi     # SDI
u1[5] += gnd      # LDAC (immediate update)
u1[6] += vref     # Vref
u1[7] += gnd      # Vss
u1[8] += Net("DAC_RAW") # Vout

# Decoupling for DAC
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

# CS Pull-up resistor
r_cs = R_0805(value="10k")
vdd += r_cs[1]
cs += r_cs[2]

# --- RC Filter ---
# Filter between DAC output and Op-Amp input
r_filt = R_0805(value="1k")
c_filt = C_0805(value="1uF")
net_filt_out = Net("FILT_OUT")

u1[8] += r_filt[1]
r_filt[2] += net_filt_out
net_filt_out += c_filt[1]
c_filt[2] += gnd

# --- OPA328 Buffer ---
u2 = Part("test", "OPA328", footprint="test:OPA328")
u2[5] += vdd      # V+
u2[2] += gnd      # V-
u2[3] += net_filt_out  # +IN (Non-inverting input)
u2[1] += vout     # OUT
u2[4] += vout     # -IN (Feedback for unity gain)

# Decoupling for Op-Amp
c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

ERC()
