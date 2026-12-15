from skidl import *

# Define Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
pet_p = Net("PETp0")
pet_n = Net("PETn0")
per_p = Net("PERp0")
per_n = Net("PERn0")
perst = Net("PERST")
v3v = Net("3V3")
v12 = Net("12V")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Interface Connector to provide drivers for the input nets and endpoints for outputs
# This prevents "No drivers" and "No pins attached" ERC errors.
conn = Part("test", "PCIe_Conn", footprint="test:PCIe_Conn")
conn[1] += v12
conn[2] += v3v
conn[3] += gnd
conn[4] += refclk_p
conn[5] += refclk_n
conn[6] += perst
conn[7] += pet_p
conn[8] += pet_n
conn[9] += per_p
conn[10] += per_n

# ESD Protection - One IC for both TX and RX pairs
# Pins: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[1] += pet_p  # TX+
esd[2] += pet_n  # TX-
esd[3] += gnd
esd[4] += per_p  # RX+
esd[5] += per_n  # RX-
esd[8] += gnd
esd[6] += NC
esd[7] += NC
esd[9] += NC
esd[10] += NC

# PERST Reset Pull-up
r_perst = R_0805(value="10k")
r_perst[1] += v3v
r_perst[2] += perst

# Power Decoupling for 3.3V Rail
c_dec1 = C_0805(value="100nF")
c_dec1[1] += v3v
c_dec1[2] += gnd

c_dec2 = C_0805(value="1uF")
c_dec2[1] += v3v
c_dec2[2] += gnd

ERC()
