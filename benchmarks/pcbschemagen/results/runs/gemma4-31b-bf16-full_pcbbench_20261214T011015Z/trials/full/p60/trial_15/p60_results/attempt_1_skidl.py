from skidl import *

# Define Nets
# Inputs
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")
vdd33    = Net("3V3")
vdd12    = Net("12V")
gnd      = Net("GND")

# Outputs
petp0    = Net("PETp0")
petn0    = Net("PETn0")
perp0    = Net("PERp0")
pern0    = Net("PERn0")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling
c_dec = C_0805(value="100nF")
c_dec[1] += vdd33
c_dec[2] += gnd

# ESD Protection for TX Pair (PETp0, PETn0)
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0  # D1+
esd1[2] += petn0  # D1-
esd1[3] += gnd    # GND
esd1[4] += NC     # D2+ (unused)
esd1[5] += NC     # D2- (unused)
esd1[6] += NC     # NC
esd1[7] += NC     # NC
esd1[8] += gnd    # GND
esd1[9] += NC     # NC
esd1[10] += NC    # NC

# ESD Protection for RX Pair (PERp0, PERn0)
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += perp0  # D1+
esd2[2] += pern0  # D1-
esd2[3] += gnd    # GND
esd2[4] += NC     # D2+ (unused)
esd2[5] += NC     # D2- (unused)
esd2[6] += NC     # NC
esd2[7] += NC     # NC
esd2[8] += gnd    # GND
esd2[9] += NC     # NC
esd2[10] += NC    # NC

# Reference Clock and Reset routing (Direct pass-through for this interface layer)
# In a real design, these might have AC coupling caps or series resistors, 
# but based on the provided components and task, they are direct connections.
# Since the output names aren't specified for these, we treat the input nets 
# as the interface signals.

ERC()
