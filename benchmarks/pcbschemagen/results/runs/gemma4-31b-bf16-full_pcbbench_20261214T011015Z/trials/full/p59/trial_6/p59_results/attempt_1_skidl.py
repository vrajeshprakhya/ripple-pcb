from skidl import *

# Define Power and Ground Nets
vdd = Net("VDD")
gnd = Net("GND")

# Define Control Signal Nets
clk_net = Net("CLK")
cke_net = Net("CKE")
cs_net = Net("CS")
ras_net = Net("RAS")
cas_net = Net("CAS")
we_net = Net("WE")
dqm_l = Net("DQM_L")
dqm_u = Net("DQM_U")

# Define Address and Data Buses
# Address: A0-A12, BS0, BS1
addr_bus = [Net(f"ADDR_{i}") for i in range(13)]
bs_bus = [Net(f"BS_{i}") for i in range(2)]
# Data: DQ0-DQ15
data_bus = [Net(f"DATA_{i}") for i in range(16)]

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power Connections
u1[1, 14, 27] += vdd        # VDD
u1[3, 9, 43, 49] += vdd     # VDDQ
u1[28, 41, 54] += gnd       # VSS
u1[6, 12, 46, 52] += gnd    # VSSQ

# Control Signal Connections
u1[38] += clk_net           # CLK
u1[37] += cke_net           # CKE
u1[19] += cs_net            # CS#
u1[18] += ras_net           # RAS#
u1[17] += cas_net           # CAS#
u1[16] += we_net            # WE#
u1[15] += dqm_l             # LDQM
u1[39] += dqm_u             # UDQM

# Address Bus Connections
u1[23] += addr_bus[0]       # A0
u1[24] += addr_bus[1]       # A1
u1[25] += addr_bus[2]       # A2
u1[26] += addr_bus[3]       # A3
u1[29] += addr_bus[4]       # A4
u1[30] += addr_bus[5]       # A5
u1[31] += addr_bus[6]       # A6
u1[32] += addr_bus[7]       # A7
u1[33] += addr_bus[8]       # A8
u1[34] += addr_bus[9]       # A9
u1[22] += addr_bus[10]      # A10
u1[35] += addr_bus[11]      # A11
u1[36] += addr_bus[12]      # A12
u1[20] += bs_bus[0]         # BS0
u1[21] += bs_bus[1]         # BS1

# Data Bus Connections
u1[2] += data_bus[0]        # DQ0
u1[4] += data_bus[1]        # DQ1
u1[5] += data_bus[2]        # DQ2
u1[7] += data_bus[3]        # DQ3
u1[8] += data_bus[4]        # DQ4
u1[10] += data_bus[5]       # DQ5
u1[11] += data_bus[6]       # DQ6
u1[13] += data_bus[7]       # DQ7
u1[42] += data_bus[8]       # DQ8
u1[44] += data_bus[9]       # DQ9
u1[45] += data_bus[10]      # DQ10
u1[47] += data_bus[11]      # DQ11
u1[48] += data_bus[12]      # DQ12
u1[50] += data_bus[13]      # DQ13
u1[51] += data_bus[14]      # DQ14
u1[53] += data_bus[15]      # DQ15

# Unused pins
u1[40] += NC

# Decoupling Capacitors (100nF for each VDD/VDDQ pin)
# VDD pins: 1, 14, 27
# VDDQ pins: 3, 9, 43, 49
power_pins = [1, 14, 27, 3, 9, 43, 49]
for pin in power_pins:
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

ERC()
