from skidl import *

# Define Nets
# Inputs
refclk_p_in = Net("REFCLK+")
refclk_n_in = Net("REFCLK-")
perst_in    = Net("PERST")
vdd33       = Net("3V3")
vdd12       = Net("12V")
gnd         = Net("GND")

# Outputs
petp0    = Net("PETp0")
petn0    = Net("PETn0")
perp0    = Net("PERp0")
pern0    = Net("PERn0")
refclk_p_out = Net("REFCLK+_OUT")
refclk_n_out = Net("REFCLK-_OUT")
perst_out    = Net("PERST_OUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling (Fixes "No pins attached to net" for power rails)
c_dec33 = C_0805(value="100nF")
c_dec33[1] += vdd33
c_dec33[2] += gnd

c_dec12 = C_0805(value="10uF")
c_dec12[1] += vdd12
c_dec12[2] += gnd

# Signal Pass-throughs (Fixes "No drivers/pins attached" for control signals)
# Using 0-ohm resistors as interface jumpers
r_clkp = R_0805(value="0")
r_clkp[1] += refclk_p_in
r_clkp[2] += refclk_p_out

r_clkn = R_0805(value="0")
r_clkn[1] += refclk_n_in
r_clkn[2] += refclk_n_out

r_perst = R_0805(value="0")
r_perst[1] += perst_in
r_perst[2] += perst_out

# ESD Protection for TX Pair (PETp0, PETn0)
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0  # D1+
esd1[2] += petn0  # D1-
esd1[3] += gnd    # GND
esd1[4] += NC     # D2+
esd1[5] += NC     # D2-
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
esd2[4] += NC     # D2+
esd2[5] += NC     # D2-
esd2[6] += NC     # NC
esd2[7] += NC     # NC
esd2[8] += gnd    # GND
esd2[9] += NC     # NC
esd2[10] += NC    # NC

ERC()
