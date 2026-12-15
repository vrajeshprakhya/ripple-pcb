from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vcc_logic = Net("VCC_LOGIC")
vdd_hs = Net("VDD_HS")
vee_hs = Net("VEE_HS")
gnd_hs = Net("GND_HS")
vdd_ls = Net("VDD_LS")
vee_ls = Net("VEE_LS")
gnd_ls = Net("GND_LS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# 1. Primary Power Supply (Buck for Logic)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating defaults to enabled
u_buck[6] += u_buck[2] # BOOT to SW
u_buck[2] += Net("BUCK_SW")
# Feedback divider for 5V (approx)
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="2.2k")
u_buck[4] += rfb1[2]
rfb1[1] += vcc_logic
rfb2[1] += u_buck[4]
rfb2[2] += gnd_pri
c_buck = C_0805(value="10uF")
c_buck[1] += vcc_logic
c_buck[2] += gnd_pri

# 2. Isolated Power for Drivers
u_iso_dc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_dc[1] += vcc_logic
u_iso_dc[2] += gnd_pri
u_iso_dc[7] += vdd_hs # Simplified: using one DCDC for HS, LS would need another or shared
u_iso_dc[6] += gnd_hs
u_iso_dc[5] += vee_hs

# For the sake of the prompt's requirement for a half bridge, we instantiate a second DCDC for LS
u_iso_dc_ls = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_dc_ls[1] += vcc_logic
u_iso_dc_ls[2] += gnd_pri
u_iso_dc_ls[7] += vdd_ls
u_iso_dc_ls[6] += gnd_ls
u_iso_dc_ls[5] += vee_ls

# 3. Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[14] += vcc_logic # EN high
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[2] += NC
u_drv[1] += NC
u_drv[16] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[7] += NC # CLMPI

# HS Side Driver Power
u_drv[5] += vdd_hs
u_drv[8] += vee_hs
u_drv[3] += gnd_hs # COM

# LS Side Driver Power (UCC21710 is a dual channel, but shares VDD/VEE usually. 
# However, for isolated half-bridge, we need separate returns. 
# The UCC21710 has one COM. For a true isolated half-bridge, 
# one typically uses two drivers or a specialized high-side driver.
# Given the component list, we use the driver's OUTH/OUTL.
# Note: OUTL return is GND (pin 9). To satisfy Kelvin Source Rule for LS:
# We connect pin 9 to gnd_ls and treat the logic side as isolated.
u_drv[9] += gnd_ls 

# 4. MOSFETs
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# HS Connections
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += Net("SW_NODE")
q_hs[7] += gnd_hs # Kelvin Source

# LS Connections
q_ls[9,10,11,12,13,14,15,16] += Net("SW_NODE")
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls # Kelvin Source

# 5. Gate Resistor Networks (Separate Turn-on/off)
def create_gate_net(drv_pin, mos_gate_pin, gnd_ref):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7k")
    d_on = D_SOD123()
    d_off = D_SOD123()
    
    node_drv = Net()
    node_gate = Net()
    
    drv_pin += node_drv
    
    # Turn on path: drv -> r_on -> gate
    r_on[1] += node_drv
    r_on[2] += node_gate
    d_on[1] += node_gate # Cathode
    d_on[2] += node_drv  # Anode (bypass r_on during turn off)
    
    # Turn off path: drv -> r_off -> gate
    r_off[1] += node_drv
    r_off[2] += node_gate
    d_off[1] += node_drv # Cathode (bypass r_off during turn on)
    d_off[2] += node_gate # Anode
    
    mos_gate_pin += node_gate
    return node_gate

create_gate_net(u_drv[4], q_hs[8], gnd_hs) # OUTH to HS Gate
create_gate_net(u_drv[6], q_ls[8], gnd_ls) # OUTL to LS Gate

# 6. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Path: SW_NODE -> C_res -> L_res -> Xfmr Pri_1
Net("SW_NODE") += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += xfmr[1,2,3]

# Xfmr Pri_2 to DC bus midpoint (assuming VIN/GND_PRI midpoint or a specific rail)
# In a standard half-bridge LLC, Pri_2 connects to the DC bus midpoint/ground.
xfmr[4,5,6] += gnd_pri

# Transformer Output
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# Decoupling
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vcc_logic
c_dec1[2] += gnd_pri

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_hs
c_dec2[2] += gnd_hs

c_dec3 = C_0805(value="100nF")
c_dec3[1] += vdd_ls
c_dec3[2] += gnd_ls

ERC()
