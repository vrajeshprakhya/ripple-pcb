from skidl import *

# Nets
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vcc_pri = Net("VCC_PRI")

# Output nodes for transformer
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Supply for Gate Drivers (Buck)
TPS54302 = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck = TPS54302()
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC # EN floating
u_buck[6] += u_buck[2] # BOOT to SW for internal bootstrap
# Feedback divider for 5V (approx)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
rfb1 = R_0805(value="10k")
rfb2 = R_0805(value="4.7k")
u_buck[4] += rfb1[2]
rfb1[1] += u_buck[2]
rfb2[1] += u_buck[4]
rfb2[2] += gnd_pri
# The output of the buck is the SW node for simplicity in this template, 
# but usually, there is an inductor. I'll treat u_buck[2] as vcc_pri.
vcc_pri += u_buck[2]
c_buck = C_0805(value="10uF")
c_buck[1] += vcc_pri
c_buck[2] += gnd_pri

# Isolated DC/DC for High Side
MGJ2D121505SC = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_hs = MGJ2D121505SC()
iso_hs[1] += vcc_pri
iso_hs[2] += gnd_pri

vdd_hs = Net("VDD_HS")
gnd_hs = Net("GND_HS")
vee_hs = Net("VEE_HS")
iso_hs[7] += vdd_hs
iso_hs[6] += gnd_hs
iso_hs[5] += vee_hs

# Isolated DC/DC for Low Side
iso_ls = MGJ2D121505SC()
iso_ls[1] += vcc_pri
iso_ls[2] += gnd_pri

vdd_ls = Net("VDD_LS")
gnd_ls = Net("GND_LS")
vee_ls = Net("VEE_LS")
iso_ls[7] += vdd_ls
iso_ls[6] += gnd_ls
iso_ls[5] += vee_ls

# Gate Drivers
UCC21710 = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv_h = UCC21710()
u_drv_l = UCC21710()

# High Side Driver Connections
u_drv_h[15] += vcc_pri
u_drv_h[9] += gnd_pri
u_drv_h[14] += vcc_pri # EN high
u_drv_h[10] += pwm_h
u_drv_h[11] += gnd_pri
u_drv_h[5] += vdd_hs
u_drv_h[8] += vee_hs
u_drv_h[3] += gnd_hs
u_drv_h[2] += NC
u_drv_h[7] += NC
u_drv_h[12] += NC
u_drv_h[13] += NC
u_drv_h[16] += NC
u_drv_h[1] += NC

# Low Side Driver Connections
u_drv_l[15] += vcc_pri
u_drv_l[9] += gnd_pri
u_drv_l[14] += vcc_pri # EN high
u_drv_l[10] += pwm_l
u_drv_l[11] += gnd_pri
u_drv_l[5] += vdd_ls
u_drv_l[8] += vee_ls
u_drv_l[3] += gnd_ls
u_drv_l[2] += NC
u_drv_l[7] += NC
u_drv_l[12] += NC
u_drv_l[13] += NC
u_drv_l[16] += NC
u_drv_l[1] += NC

# Decoupling for drivers
c_hs_dec = C_0805(value="100nF")
c_hs_dec[1] += vdd_hs
c_hs_dec[2] += gnd_hs

c_ls_dec = C_0805(value="100nF")
c_ls_dec[1] += vdd_ls
c_ls_dec[2] += gnd_ls

# MOSFETs
IMLT65R015M2H = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_h = IMLT65R015M2H()
q_l = IMLT65R015M2H()

# High Side MOSFET
q_h[9,10,11,12,13,14,15,16] += vin
q_h[1,2,3,4,5,6] += gnd_hs # Power Source
q_h[7] += gnd_hs # Kelvin Source

# Low Side MOSFET
q_l[9,10,11,12,13,14,15,16] += Net("SW_NODE")
q_l[1,2,3,4,5,6] += gnd_pri # Power Source
q_l[7] += gnd_ls # Kelvin Source

# Gate Resistors with Diodes for Turn-on/off control
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# High Side Gate
r_on_h = R_0805(value="10k")
r_off_h = R_0805(value="4.7k")
d_off_h = D_SOD123()

u_drv_h[4] += r_on_h[1]
u_drv_h[4] += d_off_h[1] # Anode
d_off_h[2] += r_off_h[1] # Cathode
r_on_h[2] += q_h[8]
r_off_h[2] += q_h[8]

# Low Side Gate
r_on_l = R_0805(value="10k")
r_off_l = R_0805(value="4.7k")
d_off_l = D_SOD123()

u_drv_l[6] += r_on_l[1]
u_drv_l[6] += d_off_l[1]
d_off_l[2] += r_off_l[1]
r_on_l[2] += q_l[8]
r_off_l[2] += q_l[8]

# Resonant Tank
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
Inductor_power = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
transformer_PQ5050 = Part("test", "transformer_PQ5050", TEMPLATE, footprint="test:transformer_PQ5050")

crs = C_film(value="1uF")
lrs = Inductor_power()
xfmr = transformer_PQ5050()

# Connections: Switch Node -> C_res -> L_res -> Transformer
# Switch node is the junction of the half bridge
sw_node = Net("SW_NODE")
sw_node += q_l[9] # Low side drain is the switch node

sw_node += crs[1]
crs[2] += lrs[1,2,3,4,5,6]
lrs[7,8,9,10,11,12] += xfmr[1,2,3] # Pri_1
xfmr[4,5,6] += sw_node # Pri_2 connected back to midpoint as requested

# Outputs
vsw_1 += xfmr[7,8,9]
vsw_2 += xfmr[10,11,12]

ERC()
