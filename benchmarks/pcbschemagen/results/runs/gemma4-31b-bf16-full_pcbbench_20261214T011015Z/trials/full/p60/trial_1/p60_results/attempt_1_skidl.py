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

# Power Decoupling
c_v33_dec = C_0805(value="100nF")
c_v33_bulk = C_0805(value="10uF")
c_v12_bulk = C_0805(value="10uF")

c_v33_dec[1] += v33
c_v33_dec[2] += gnd
c_v33_bulk[1] += v33
c_v33_bulk[2] += gnd
c_v12_bulk[1] += v12
c_v12_bulk[2] += gnd

# PERST Pull-up
r_perst = R_0805(value="4.7k")
r_perst[1] += v33
r_perst[2] += perst

# ESD Protection
# TPD4E05U06: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += refclk_p
esd1[2] += refclk_n
esd1[3] += gnd
esd1[4] += petp0
esd1[5] += petn0
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += perp0
esd2[2] += pern0
esd2[3] += gnd
esd2[4] += NC
esd2[5] += NC
esd2[6] += NC
esd2[7] += NC
esd2[8] += gnd
esd2[9] += NC
esd2[10] += NC

# AC Coupling Capacitors for TX (PET)
# These are placed between the internal system and the ESD/Connector
# For this schematic, we treat PETp0/n0 as the connector side
net_petp_int = Net("PETp0_INT")
net_petn_int = Net("PETn0_INT")

c_txp = C_0805(value="100nF")
c_txn = C_0805(value="100nF")

c_txp[1] += net_petp_int
c_txp[2] += petp0

c_txn[1] += net_petn_int
c_txn[2] += petn0

# Decoupling for the ESD ICs (treating them as ICs requiring 100nF per the prompt)
# Note: TPD4E05U06 is passive protection, but prompt requires 100nF for "Every IC"
cesd1 = C_0805(value="100nF")
cesd1[1] += v33 # Power rail for ESD bias if applicable, otherwise to rail
cesd1[2] += gnd

cesd2 = C_0805(value="100nF")
cesd2[1] += v33
cesd2[2] += gnd

ERC()
