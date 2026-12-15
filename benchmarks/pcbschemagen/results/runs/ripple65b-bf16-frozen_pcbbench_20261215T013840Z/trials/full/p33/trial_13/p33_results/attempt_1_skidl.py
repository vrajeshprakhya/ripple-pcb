from skidl import *

# Nets
vin   = Net("VIN")
vref  = Net("VREF")
gnd   = Net("GND")
vin_f = Net("VIN_F")      # internal filtered input to REF3033
out_raw = Net("OUT_RAW")  # internal REF3033 OUT node

# REF3033 voltage reference
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin_f            # IN
u1[2] += out_raw          # OUT
u1[3] += gnd              # GND

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input filter: VIN -> 1k -> VIN_F -> 100nF -> GND
r_in = R_0805(value="1k")
c_in = C_0805(value="100nF")

vin  += r_in[1]
r_in[2] += vin_f
vin_f += c_in[1]
c_in[2] += gnd

# Output decoupling: OUT -> 100nF -> GND
c_out_dec = C_0805(value="100nF")
out_raw += c_out_dec[1]
c_out_dec[2] += gnd

# Output filter: OUT -> 100R -> VREF -> 100nF -> GND
r_out = R_0805(value="100")
c_out_filt = C_0805(value="100nF")

out_raw += r_out[1]
r_out[2] += vref
vref += c_out_filt[1]
c_out_filt[2] += gnd

ERC()
