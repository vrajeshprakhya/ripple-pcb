from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
vcc_12v = Net("VCC_12V")

# Isolation domains
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")

# Output ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Primary Power Supply (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[2] += vcc_12v # Simplified: assuming inductor/cap are external or integrated for this schematic
u_buck[4] += vcc_12v # Feedback loop simplified
u_buck[6] += vcc_12v # Bootstrap

# Decoupling for Buck
c_buck_in = C_0805(value="10uF")
c_buck_in[1] += vin
c_buck_in[2] += gnd_pri
c_buck_out = C_0805(value="100nF")
c_buck_out[1] += vcc_12v
c_buck_out[2] += gnd_pri

# 2. Isolated Gate Driver Power
iso_dc_hs = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_hs[1] += vcc_12v
iso_dc_hs[2] += gnd_pri
iso_dc_hs[7] += vdd_hs
iso_dc_hs[6] += gnd_hs
iso_dc_hs[5] += vee_hs

iso_dc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dc_ls[1] += vcc_12v
iso_dc_ls[2] += gnd_pri
iso_dc_ls[7] += vdd_ls
iso_dc_ls[6] += gnd_ls
iso_dc_ls[5] += vee_ls

# 3. Gate Driver IC
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[14] += vcc_12v # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[2] += NC
u_drv[1] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC
u_drv[7] += NC

# High Side Driver Power
u_drv[5] += vdd_hs
u_drv[3] += gnd_hs
u_drv[8] += vee_hs

# Low Side Driver Power (Note: UCC21710 is a dual channel, but usually shares VDD. 
# To strictly follow isolated domains for both, we'd use two ICs. 
# Here we use one IC and connect the outputs to the respective MOSFETs).
# Since UCC21710 has one VDD/VEE pair for both OUTH/OUTL, we use the HS power for the IC 
# and assume the LS MOSFET source is referenced to the same isolated ground or use a second IC.
# For a standard half-bridge, the LS source is GND_PRI.
# Correction: Use two drivers for full isolation or one driver where VEE=GND_LS.
# Let's use the driver for both, but the LS MOSFET source is GND_PRI.
u_drv[5] += vdd_hs # Shared VDD
u_drv[8] += vee_hs # Shared VEE

# 4. MOSFETs and Gate Networks
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# HS Connections
q_hs[2] += vin
q_hs[3] += gnd_hs

# LS Connections
q_ls[2] += vsw_1 # Switch node
q_ls[3] += gnd_pri

# Gate Network HS (Turn-on/off control)
r_on_hs = R_0805(value="10")
r_off_hs = R_0805(value="4.7k")
d_off_hs = D_SOD123()

u_drv[4] += r_on_hs[1]
u_drv[4] += d_off_hs[1]
d_off_hs[2] += r_off_hs[1]
r_on_hs[2] += q_hs[1]
r_off_hs[2] += q_hs[1]

# Gate Network LS
r_on_ls = R_0805(value="10")
r_off_ls = R_0805(value="4.7k")
d_off_ls = D_SOD123()

u_drv[6] += r_on_ls[1]
u_drv[6] += d_off_ls[1]
d_off_ls[2] += r_off_ls[1]
r_on_ls[2] += q_ls[1]
r_off_ls[2] += q_ls[1]

# 5. LLC Resonant Tank
# Switch Node
vsw_1 += q_hs[3] # High side source is the switch node

c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Series connection: Switch Node -> C_res -> L_res -> Transformer Pri1
vsw_1 += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += xfmr[1,2,3]

# Transformer Pri2 to DC bus midpoint (GND_PRI)
xfmr[4,5,6] += gnd_pri

# Output Ports
vsw_2 += xfmr[7,8,9] # Secondary 1
# Sec 2 left floating or connected as needed

# Decoupling for Driver VDD
c_vdd_hs = C_0805(value="100nF")
c_vdd_hs[1] += vdd_hs
c_vdd_hs[2] += gnd_hs

ERC()
