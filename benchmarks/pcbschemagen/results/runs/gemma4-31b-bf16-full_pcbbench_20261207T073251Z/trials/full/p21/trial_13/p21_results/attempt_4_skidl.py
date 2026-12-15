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

# Resonant Tank Nets
sw_node = Net("SW_NODE")
res_node_1 = Net("RES_NODE_1")
res_node_2 = Net("RES_NODE_2")
xfmr_pri_ret = Net("XFMR_PRI_RET")

# Output Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Power Supply (Fixed TPS54302 Topology) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin 
u_buck[1] += gnd_pri
sw_buck = Net("SW_BUCK")
u_buck[2] += sw_buck
u_buck[5] += Net("NC_BUCK_EN") # Unique NC net
u_buck[4] += vdd_logic # Feedback
u_buck[6] += sw_buck # Boot strap connects to SW

# Buck Output Filter to create VDD_LOGIC
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
l_buck[1] += sw_buck
l_buck[2] += vdd_logic
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += vdd_logic
c_buck_out[2] += gnd_pri

# Decoupling for buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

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
u_drv[14] += vdd_logic 
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[12] += Net("NC_DRV_RDY")
u_drv[13] += Net("NC_DRV_FLT")
u_drv[1] += Net("NC_DRV_AIN")
u_drv[2] += Net("NC_DRV_OC")
u_drv[16] += Net("NC_DRV_APWM")
u_drv[7] += Net("NC_DRV_CLMPI")

u_drv[5] += vdd_hs 
u_drv[8] += vee_hs 
u_drv[3] += gnd_hs 

# --- MOSFETs ---
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High Side
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += sw_node
q_hs[7] += gnd_hs # Kelvin Source

# Low Side
q_ls[9,10,11,12,13,14,15,16] += sw_node
q_ls[1,2,3,4,5,6] += gnd_pri
ks_ls = Net("KS_LS")
q_ls[7] += ks_ls # Distinct Kelvin Source net

u_drv[4] += Net("G_HS_DRV") 
u_drv[6] += Net("G_LS_DRV") 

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
add_gate_drive(Net("G_LS_DRV"), q_ls[8], ks_ls)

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
xfmr_pri_ret += gnd_pri 

xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# --- Decoupling ---
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd_logic
c_dec1[2] += gnd_pri

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd_hs
c_dec2[2] += gnd_hs

ERC()
