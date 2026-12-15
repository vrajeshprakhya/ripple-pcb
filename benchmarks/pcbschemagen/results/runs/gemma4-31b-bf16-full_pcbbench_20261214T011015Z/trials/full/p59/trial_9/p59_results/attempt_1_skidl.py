from skidl import *

# Define Power and Ground Nets
vdd = Net("VDD")
gnd = Net("GND")

# Define Control Nets
clk_net = Net("CLK")
cke_net = Net("CKE")
cs_net  = Net("CS")
ras_net = Net("RAS")
cas_net = Net("CAS")
we_net  = Net("WE")
dqm_l   = Net("DQM_L")
dqm_u   = Net("DQM_U")

# Define Address and Data Bus Nets
addr_nets = [Net(f"ADDR_{i}") for i in range(14)] # A0-A12 + BS0-BS1
data_nets = [Net(f"DATA_{i}") for i in range(16)] # DQ0-DQ15

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power Connections
u1[1, 14, 27] += vdd    # VDD
u1[3, 9, 43, 49] += vdd # VDDQ
u1[28, 41, 54] += gnd   # VSS
u1[6, 12, 46, 52] += gnd # VSSQ

# Decoupling Capacitors (100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for _ in range(4):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# Control Signal Connections
u1[38] += clk_net
u1[37] += cke_net
u1[19] += cs_net
u1[18] += ras_net
u1[17] += cas_net
u1[16] += we_net
u1[15] += dqm_l
u1[39] += dqm_u

# Address Bus Connections
# A0-A9
u1[23] += addr_nets[0]  # A0
u1[24] += addr_nets[1]  # A1
u1[25] += addr_nets[2]  # A2
u1[26] += addr_nets[3]  # A3
u1[29] += addr_nets[4]  # A4
u1[30] += addr_nets[5]  # A5
u1[31] += addr_nets[6]  # A6
u1[32] += addr_nets[7]  # A7
u1[33] += addr_nets[8]  # A8
u1[34] += addr_nets[9]  # A9
# A10-A12
u1[22] += addr_nets[10] # A10
u1[35] += addr_nets[11] # A11
u1[36] += addr_nets[12] # A12
# Bank Selects
u1[20] += addr_nets[13] # BS0 (Mapping BS0 to index 13)
u1[21] += Net("ADDR_14") # BS1 (Adding one more for BS1)

# Data Bus Connections
u1[2]  += data_nets[0]  # DQ0
u1[4]  += data_nets[1]  # DQ1
u1[5]  += data_nets[2]  # DQ2
u1[7]  += data_nets[3]  # DQ3
u1[8]  += data_nets[4]  # DQ4
u1[10] += data_nets[5]  # DQ5
u1[11] += data_nets[6]  # DQ6
u1[13] += data_nets[7]  # DQ7
u1[42] += data_nets[8]  # DQ8
u1[44] += data_nets[9]  # DQ9
u1[45] += data_nets[10] # DQ10
u1[47] += data_nets[11] # DQ11
u1[48] += data_nets[12] # DQ12
u1[50] += data_nets[13] # DQ13
u1[51] += data_nets[14] # DQ14
u1[53] += data_nets[15] # DQ15

# Unused pins
u1[40] += NC

ERC()
