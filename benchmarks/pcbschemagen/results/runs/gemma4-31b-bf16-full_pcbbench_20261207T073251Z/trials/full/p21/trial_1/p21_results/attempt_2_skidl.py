from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
gnd_pri = Net("GND_PRI")
vcc_logic = Net("VCC_LOGIC")

# Isolated Power Nets
vdd_iso = Net("VDD_ISO")
vee_iso = Net("VEE_ISO")
gnd_iso = Net("GND_ISO")

# Resonant Tank Nets
sw_node = Net("SW_NODE")
res_node_1 = Net("RES_NODE_1")
res_node_2 = Net("RES_NODE_2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Power Supply ---
# Buck for primary logic
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC
u_buck[6] += NC 
# Feedback loop for logic voltage
rfb = R_0805(value="10k")
u_buck[4] += rfb[1]
rfb[2] += gnd_pri
u_buck[2] += vcc_logic

# Decoupling for Buck
cbuck = C_0805(value="100nF")
cbuck[1] += vcc_logic
cbuck[2] += gnd_pri

# Isolated DC/DC for Gate Driver
iso_dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dcdc[1] += vcc_logic
iso_dcdc[2] += gnd_pri
iso_dcdc[7] += vdd_iso
iso_dcdc[6] += gnd_iso
iso_dcdc[5] += vee_iso

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_logic
u_drv[9] += gnd_pri
u_drv[14] += vcc_logic # Enable
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[1] += NC # AIN
u_drv[2] += NC # OC
u_drv[7] += NC # CLMPI - Fixed ERC
u_drv[12] += NC # RDY
u_drv[13] += NC # FLT
u_drv[16] += NC # APWM

# Driver Power Connections
u_drv[5] += vdd_iso
u_drv[8] += vee_iso
u_drv[3] += gnd_iso # COM

# --- MOSFETs ---
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High Side MOSFET
q_hs[9,10,11,12,13,14,15,16] += vin
q_hs[1,2,3,4,5,6] += sw_node
q_hs[7] += gnd_iso # Kelvin Source

# Low Side MOSFET
q_ls[9,10,11,12,13,14,15,16] += sw_node
q_ls[1,2,3,4,5,6] += gnd_pri
q_ls[7] += gnd_iso # Kelvin Source (Shared driver return)

# --- Gate Drive Networks ---
# High Side Gate
rg_h_on = R_0805(value="10")
rg_h_off = R_0805(value="10")
dg_h = D_BAT165()

u_drv[4] += rg_h_on[1]
rg_h_on[2] += q_hs[8]
u_drv[4] += dg_h[1] 
dg_h[2] += rg_h_off[1] 
rg_h_off[2] += q_hs[8]

# Low Side Gate
rg_l_on = R_0805(value="10")
rg_l_off = R_0805(value="10")
dg_l = D_BAT165()

u_drv[6] += rg_l_on[1]
rg_l_on[2] += q_ls[8]
u_drv[6] += dg_l[1]
dg_l[2] += rg_l_off[1]
rg_l_off[2] += q_ls[8]

# --- LLC Resonant Tank ---
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

sw_node += c_res[1]
c_res[2] += res_node_1
res_node_1 += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += res_node_2
res_node_2 += xfmr[1,2,3] # Pri_1
xfmr[4,5,6] += gnd_pri    # Pri_2 connected to DC bus midpoint/ground

# Transformer output ports
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# Decoupling for Driver VDD
cdrv = C_0805(value="100nF")
cdrv[1] += vdd_iso
cdrv[2] += gnd_iso

ERC()
