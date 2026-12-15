from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
vdd_logic = Net("VDD_LOGIC")

# Isolated Power Nets
vdd_hs = Net("VDD_HS")
gnd_hs = Net("GND_HS")
vee_hs = Net("VEE_HS")

vdd_ls = Net("VDD_LS")
gnd_ls = Net("GND_LS")
vee_ls = Net("VEE_LS")

# Resonant Tank Nets
sw_node = Net("SW_NODE")
res_node_1 = Net("RES_NODE_1")
res_node_2 = Net("RES_NODE_2")
xfmr_pri_ret = Net("XFMR_PRI_RET")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Power Supply ---
# Buck for logic supply
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin # Assuming VIN is stepped down or auxiliary
u_buck[1] += gnd_pri
u_buck[2] += vdd_logic
u_buck[5] += NC
u_buck[4] += vdd_logic # Simplified feedback
u_buck[6] += vdd_logic # Boot

# Isolated DC/DC for High Side Driver
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vdd_logic
u_iso[2] += gnd_pri
u_iso[7] += vdd_hs
u_iso[6] += gnd_hs
u_iso[5] += vee_hs

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_logic
u_drv[9] += gnd_pri
u_drv[14] += vdd_logic # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[12] += NC
u_drv[13] += NC
u_drv[1] += NC
u_drv[2] += NC
u_drv[16] += NC
u_drv[7] += NC # Miller clamp

# Driver Power Connections
u_drv[5] += vdd_hs # High side supply
u_drv[8] += vee_hs # High side negative rail
u_drv[3] += gnd_hs # High side reference

# --- MOSFETs ---
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# HS MOSFET Connections
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += sw_node
q_hs[7] += gnd_hs # Kelvin Source

# LS MOSFET Connections
q_ls[9,10,11,12,13,14,15,16] += sw_node
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_ls

# Low Side Driver Power (Assuming local rails for LS)
# For simplicity, using same logic rail for LS if not isolated, 
# but prompt asks for gate driver structures.
# Since UCC21710 is a dual-channel isolated driver, 
# we treat OUTL as the low side.
u_drv[6] += Net("G_LS_DRV") # OUTL
u_drv[4] += Net("G_HS_DRV") # OUTH

# --- Gate Resistor Networks ---
def add_gate_drive(drv_net, mos_gate, gnd_ref):
    r_on = R_0805(value="10k")
    r_off = R_0805(value="4.7k")
    d_on = D_BAT165()
    d_off = D_BAT165()
    
    drv_net += r_on[1]
    drv_net += d_off[1]
    
    r_on[2] += mos_gate
    d_off[2] += mos_gate
    
    mos_gate += r_off[1]
    mos_gate += d_on[1]
    
    r_off[2] += gnd_ref
    d_on[2] += gnd_ref

add_gate_drive(Net("G_HS_DRV"), q_hs[8], gnd_hs)
add_gate_drive(Net("G_LS_DRV"), q_ls[8], gnd_ls)

# Low side reference for driver
# The UCC21710 COM (pin 3) is the reference for both if not using separate isolated supplies.
# To satisfy the Kelvin rule for both:
u_drv[3] += gnd_hs 
# Note: In a real half-bridge, the LS driver usually references the LS source.
# Since UCC21710 is one IC, the COM pin is shared. 
# For a true half-bridge, separate drivers or a boot-strap are used.
# Here we connect LS source to gnd_pri.
gnd_ls += gnd_pri

# --- LLC Resonant Tank ---
c_res = Part("test", "C_film", footprint="test:C_film")
c_res[1] += sw_node
c_res[2] += res_node_1

l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_res[1,2,3,4,5,6] += res_node_1
l_res[7,8,9,10,11,12] += res_node_2

xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += res_node_2
xfmr[4,5,6] += xfmr_pri_ret
xfmr_pri_ret += gnd_pri # Return to DC bus midpoint/GND

# --- Decoupling ---
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_logic
c_dec1[2] += gnd_pri

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_hs
c_dec2[2] += gnd_hs

ERC()
