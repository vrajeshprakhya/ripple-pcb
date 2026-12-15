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

# Power Decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += v33
c_dec1[2] += gnd

c_dec2 = C_0805(value="10uF")
c_dec2[1] += v33
c_dec2[2] += gnd

# PERST Reset Filtering
r_perst = R_0805(value="100")
c_perst = C_0805(value="100nF")
perst_filt = Net("PERST_FILT")

perst_in += r_perst[1]
r_perst[2] += perst_filt
perst_filt += c_perst[1]
c_perst[2] += gnd

# TX AC Coupling Capacitors (Required for PCIe TX)
c_txp = C_0805(value="100nF")
c_txn = C_0805(value="100nF")

# Internal signals for TX (simulated as nets)
tx_p_int = Net("TX_P_INT")
tx_n_int = Net("TX_N_INT")

tx_p_int += c_txp[1]
c_txp[2] += petp0

tx_n_int += c_txn[1]
c_txn[2] += petn0

# ESD Protection
# TPD4E05U06: 4-channel ESD protection
# Pin 1: D1+, Pin 2: D1-, Pin 3: GND, Pin 4: D2+, Pin 5: D2-, Pin 8: GND
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0    # Protects TX+
esd1[2] += petn0    # Protects TX-
esd1[3] += gnd
esd1[4] += perp0    # Protects RX+
esd1[5] += pern0    # Protects RX-
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# Reference Clock Connections
# These typically go straight to the PHY/Controller
refclk_p_int = Net("REFCLK_P_INT")
refclk_n_int = Net("REFCLK_N_INT")
refclk_p += refclk_p_int
refclk_n += refclk_n_int

ERC()
