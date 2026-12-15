from skidl import *

# ============================================================
# PCIe x1 Endpoint Connector Interface with ESD Protection
# ============================================================

# ---------- Input nets (from host / power entry) ----------
refclk_p = Net("REFCLK+")     # 100 MHz differential clock +
refclk_n = Net("REFCLK-")     # 100 MHz differential clock -
perst    = Net("PERST")       # Reset (active low)
v33      = Net("3V3")         # 3.3 V power rail
vin12    = Net("12V")         # 12 V power rail
gnd      = Net("GND")         # System ground

# ---------- Output nets (to PCIe host connector) ----------
petp0 = Net("PETp0")          # PCIe TX pair 0, positive
petn0 = Net("PETn0")          # PCIe TX pair 0, negative
perp0 = Net("PERp0")          # PCIe RX pair 0, positive
pern0 = Net("PERn0")          # PCIe RX pair 0, negative

# ============================================================
# ESD protection: PCIe TX/RX differential pairs
# TPD4E05U06 - 4-channel, 0.55 pF low-capacitance ESD array
# ============================================================
esd_data = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd_data[1]  += petp0         # D1+ protected line
esd_data[2]  += petn0         # D1- protected line
esd_data[4]  += perp0         # D2+ protected line
esd_data[5]  += pern0         # D2- protected line
esd_data[3]  += gnd           # GND
esd_data[8]  += gnd           # GND
esd_data[6]  += NC            # NC
esd_data[7]  += NC            # NC
esd_data[9]  += NC            # NC
esd_data[10] += NC            # NC

# ============================================================
# ESD protection: REFCLK+ / REFCLK- differential pair
# Second TPD4E05U06 instance, D2+/D2- left unused
# ============================================================
esd_clk = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd_clk[1]  += refclk_p       # D1+ protected line
esd_clk[2]  += refclk_n       # D1- protected line
esd_clk[4]  += NC             # D2+ unused
esd_clk[5]  += NC             # D2- unused
esd_clk[3]  += gnd            # GND
esd_clk[8]  += gnd            # GND
esd_clk[6]  += NC             # NC
esd_clk[7]  += NC             # NC
esd_clk[9]  += NC             # NC
esd_clk[10] += NC             # NC

# ============================================================
# PERST# pull-up to 3V3 (10 kOhm) - keeps reset line defined
# ============================================================
r_perst = Part("test", "R", value="10k", footprint="test:R_0805")
r_perst[1] += v33
r_perst[2] += perst

# ============================================================
# Decoupling capacitors on power rails (100 nF)
# ============================================================
c33 = Part("test", "C", value="100nF", footprint="test:C_0805")
c33[1] += v33
c33[2] += gnd

c12 = Part("test", "C", value="100nF", footprint="test:C_0805")
c12[1] += vin12
c12[2] += gnd

ERC()
