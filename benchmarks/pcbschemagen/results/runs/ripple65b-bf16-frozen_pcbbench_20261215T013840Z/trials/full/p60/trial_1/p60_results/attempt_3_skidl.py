from skidl import *

# ===================== Nets =====================
# Power rails (inputs)
vin_3v3 = Net("3V3")
vin_12v = Net("12V")
gnd     = Net("GND")

# PCIe control / reference clock (inputs from host)
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")

# PCIe TX / RX differential pairs (outputs to connector)
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Internal (post-ESD) nets
refclk_p_int = Net("REFCLK+_INT")
refclk_n_int = Net("REFCLK-_INT")
perst_int    = Net("PERST_INT")
petp0_int    = Net("PETp0_INT")
petn0_int    = Net("PETn0_INT")
perp0_int    = Net("PERp0_INT")
pern0_int    = Net("PERn0_INT")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== ESD Protection: TX/RX pairs =====================
# D1+ = PETp0, D1- = PETn0, D2+ = PERp0, D2- = PERn0
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0
esd1[2] += petn0
esd1[4] += perp0
esd1[5] += pern0
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# ===================== ESD Protection: REFCLK pair =====================
# D1+ = REFCLK+, D1- = REFCLK-
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += refclk_p
esd2[2] += refclk_n
esd2[3] += gnd
esd2[8] += gnd
esd2[4] += NC
esd2[5] += NC
esd2[6] += NC
esd2[7] += NC
esd2[9] += NC
esd2[10] += NC

# ===================== Series termination resistors (33 ohm) =====================
r_tx_p  = R_0805(value="33")
r_tx_n  = R_0805(value="33")
r_rx_p  = R_0805(value="33")
r_rx_n  = R_0805(value="33")
r_rfc_p = R_0805(value="33")
r_rfc_n = R_0805(value="33")

r_tx_p[1] += esd1[1]
r_tx_p[2] += petp0_int
r_tx_n[1] += esd1[2]
r_tx_n[2] += petn0_int
r_rx_p[1] += esd1[4]
r_rx_p[2] += perp0_int
r_rx_n[1] += esd1[5]
r_rx_n[2] += pern0_int

r_rfc_p[1] += esd2[1]
r_rfc_p[2] += refclk_p_int
r_rfc_n[1] += esd2[2]
r_rfc_n[2] += refclk_n_int

# ===================== PERST# series resistor (1k) =====================
r_perst = R_0805(value="1k")
perst += r_perst[1]
r_perst[2] += perst_int

# ===================== Decoupling: 3V3 rail =====================
c_3v3_hf = C_0805(value="100nF")
c_3v3_hf[1] += vin_3v3
c_3v3_hf[2] += gnd

c_3v3_bulk = C_0805(value="10uF")
c_3v3_bulk[1] += vin_3v3
c_3v3_bulk[2] += gnd

# ===================== Decoupling: 12V rail =====================
c_12v_hf = C_0805(value="100nF")
c_12v_hf[1] += vin_12v
c_12v_hf[2] += gnd

c_12v_bulk = C_0805(value="10uF")
c_12v_bulk[1] += vin_12v
c_12v_bulk[2] += gnd

# ===================== Additional HF decoupling near ESD clamps =====================
c_esd_hf = C_0805(value="100nF")
c_esd_hf[1] += vin_3v3
c_esd_hf[2] += gnd

ERC()
