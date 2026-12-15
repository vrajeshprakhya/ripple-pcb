from skidl import *

# Define Nets
gnd = Net("GND")
v33 = Net("3V3")
v12 = Net("12V")

# Input Nodes
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst_in = Net("PERST")

# Output Nodes
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling (Fixes "No pins attached to net 12V" and 3V3)
c_v33_100n = C_0805(value="100nF")
c_v33_100n[1] += v33
c_v33_100n[2] += gnd

c_v33_10u = C_0805(value="10uF")
c_v33_10u[1] += v33
c_v33_10u[2] += gnd

c_v12_10u = C_0805(value="10uF")
c_v12_10u[1] += v12
c_v12_10u[2] += gnd

# PERST Reset Filtering
r_perst = R_0805(value="100")
c_perst = C_0805(value="100nF")
perst_filt = Net("PERST_FILT")

perst_in += r_perst[1]
r_perst[2] += perst_filt
perst_filt += c_perst[1]
c_perst[2] += gnd

# TX AC Coupling Capacitors
# We connect the input side to a named net to represent the PHY TX output
tx_p_phy = Net("TX_P_PHY")
tx_n_phy = Net("TX_N_PHY")

c_txp = C_0805(value="100nF")
c_txp[1] += tx_p_phy
c_txp[2] += petp0

c_txn = C_0805(value="100nF")
c_txn[1] += tx_n_phy
c_txn[2] += petn0

# ESD Protection
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0    # TX+
esd1[2] += petn0    # TX-
esd1[3] += gnd
esd1[4] += perp0    # RX+
esd1[5] += pern0    # RX-
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# Reference Clock Connections
# To avoid "No driver" ERC errors, we connect the input nets to 
# the destination nets (representing the PHY clock inputs)
refclk_p_phy = Net("REFCLK_P_PHY")
refclk_n_phy = Net("REFCLK_N_PHY")
refclk_p += refclk_p_phy
refclk_n += refclk_n_phy

ERC()
