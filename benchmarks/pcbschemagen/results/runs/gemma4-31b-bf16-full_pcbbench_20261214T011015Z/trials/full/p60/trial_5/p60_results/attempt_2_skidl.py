from skidl import *

# Define Nets
gnd = Net("GND")
v3v3 = Net("3V3")
v12v = Net("12V")
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")

# PCIe TX (Transmit)
petp0_in = Net("PETp0_IN")
petn0_in = Net("PETn0_IN")
petp0_out = Net("PETp0")
petn0_out = Net("PETn0")

# PCIe RX (Receive)
perp0_in = Net("PERp0_IN")
perp0_n_in = Net("PERn0_IN")
perp0_out = Net("PERp0")
perp0_n_out = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# PCIe Connector to satisfy ERC (Input nodes)
# Creating a dummy connector part to provide physical pins for the input nets
conn = Part("test", "PCIe_Conn", footprint="test:PCIe_Conn")
conn[1] += v12v
conn[2] += v3v3
conn[3] += gnd
conn[4] += perst
conn[5] += refclk_p
conn[6] += refclk_n
conn[7] += petp0_in
conn[8] += petn0_in
conn[9] += perp0_in
conn[10] += perp0_n_in

# Decoupling for 3V3 rail
c_dec = C_0805(value="100nF")
c_dec[1] += v3v3
c_dec[2] += gnd

# AC Coupling Capacitors for TX pairs (100nF)
c_tx_p = C_0805(value="100nF")
c_tx_n = C_0805(value="100nF")

petp0_in += c_tx_p[1]
petn0_in += c_tx_n[1]

# ESD Protection
# TPD4E05U06: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# Protect TX Pair (Channel 1)
c_tx_p[2] += esd1[1]
c_tx_n[2] += esd1[2]
esd1[1] += petp0_out
esd1[2] += petn0_out

# Protect RX Pair (Channel 2)
perp0_in += esd1[4]
perp0_n_in += esd1[5]
esd1[4] += perp0_out
esd1[5] += perp0_n_out

ERC()
