from skidl import *

# Define Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")
v33 = Net("3V3")
v12 = Net("12V")
gnd = Net("GND")

petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Interface Connector to provide physical pins for all nets (Fixes ERC "No drivers/pins" error)
# We define a connector with 13 pins to cover all inputs and outputs
conn = Part("test", "Conn", footprint="test:Conn_13", pins=[1,2,3,4,5,6,7,8,9,10,11,12,13])
conn[1] += refclk_p
conn[2] += refclk_n
conn[3] += perst
conn[4] += v33
conn[5] += v12
conn[6] += gnd
conn[7] += petp0
conn[8] += petn0
conn[9] += perp0
conn[10] += pern0
# Pins 11, 12, 13 are unused
conn[11] += NC
conn[12] += NC
conn[13] += NC

# Power Filtering
c_v33_bulk = C_0805(value="1uF")
c_v33_bulk[1] += v33
c_v33_bulk[2] += gnd

c_v33_dec = C_0805(value="100nF")
c_v33_dec[1] += v33
c_v33_dec[2] += gnd

c_v12_bulk = C_0805(value="1uF")
c_v12_bulk[1] += v12
c_v12_bulk[2] += gnd

# Reset Line Pull-up
r_perst_pu = R_0805(value="10k")
r_perst_pu[1] += v33
r_perst_pu[2] += perst

# ESD Protection for Differential Pairs
# TPD4E05U06: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# Channel 1: TX Pair (PETp0/PETn0)
esd1[1] += petp0
esd1[2] += petn0

# Channel 2: RX Pair (PERp0/PERn0)
esd1[4] += perp0
esd1[5] += pern0

ERC()
