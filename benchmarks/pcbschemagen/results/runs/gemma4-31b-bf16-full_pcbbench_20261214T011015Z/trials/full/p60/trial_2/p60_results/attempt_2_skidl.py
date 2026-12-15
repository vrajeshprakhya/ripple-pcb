from skidl import *

# Define Nets
gnd = Net("GND")
vdd33 = Net("3V3")
vdd12 = Net("12V")

# Input Nodes
refclk_p_in = Net("REFCLK+")
refclk_n_in = Net("REFCLK-")
perst_in = Net("PERST")

# Internal/Output Nodes
refclk_p_out = Net("REFCLK_P_OUT")
refclk_n_out = Net("REFCLK_N_OUT")
pet_p0 = Net("PETp0")
pet_n0 = Net("PETn0")
per_p0 = Net("PERp0")
per_n0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling
c_vdd33_1 = C_0805(value="100nF")
c_vdd33_1[1] += vdd33
c_vdd33_1[2] += gnd

c_vdd33_2 = C_0805(value="10uF")
c_vdd33_2[1] += vdd33
c_vdd33_2[2] += gnd

c_vdd12 = C_0805(value="10uF")
c_vdd12[1] += vdd12
c_vdd12[2] += gnd

# PERST Pull-up (Connects input node to VDD)
r_perst = R_0805(value="4.7k")
r_perst[1] += vdd33
r_perst[2] += perst_in

# Reference Clock Series Termination (Fixes ERC "No pins attached" error)
# These resistors act as the interface between the input node and the rest of the system
r_clk_p = R_0805(value="33")
r_clk_p[1] += refclk_p_in
r_clk_p[2] += refclk_p_out

r_clk_n = R_0805(value="33")
r_clk_n[1] += refclk_n_in
r_clk_n[2] += refclk_n_out

# ESD Protection for High Speed Data Pairs
# TPD4E05U06: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += pet_p0    # D1+
esd1[2] += pet_n0    # D1-
esd1[3] += gnd       # GND
esd1[4] += per_p0    # D2+
esd1[5] += per_n0    # D2-
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd       # GND
esd1[9] += NC
esd1[10] += NC

ERC()
