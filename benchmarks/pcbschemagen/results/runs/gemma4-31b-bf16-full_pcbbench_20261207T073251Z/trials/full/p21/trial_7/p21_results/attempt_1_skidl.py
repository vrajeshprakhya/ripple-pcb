from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

gnd_pri = Net("GND_PRI")
gnd_hs = Net("GND_HS")
gnd_ls = Net("GND_LS")

vcc_pri = Net("VCC_PRI")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Power Supply Section ---
# Buck regulator for primary logic
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += vcc_pri
u_buck[4] += vcc_pri # Simplified feedback for example
u_buck[5] += NC
u_buck[6] += vcc_pri # Bootstrap simplified
c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_pri
c_buck_dec[2] += gnd_pri

# Isolated DC/DC for gate drivers
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += vcc_pri
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_drv
u_iso_pwr[6] += gnd_ls # Reference to low side ground
u_iso_pwr[5] += vee_drv

# --- Gate Driver Section ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_pri
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_pri # Enable
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[3] += gnd_ls # COM
u_drv[2] += NC
u_drv[1] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

c_drv_dec = C_0805(value="100nF")
c_drv_dec[1] += vdd_drv
c_drv_dec[2] += gnd_ls

# --- Half-Bridge Section ---
# MOSFETs
q_hi = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_lo = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET connections
q_hi[9,10,11,12,13,14,15,16] += vin
q_hi[1,2,3,4,5,6] += Net("SW_NODE")
q_hi[7] += gnd_hs # Kelvin Source

# Low-side MOSFET connections
q_lo[9,10,11,12,13,14,15,16] += Net("SW_NODE")
q_lo[1,2,3,4,5,6] += gnd_pri
q_lo[7] += gnd_ls # Kelvin Source

# Gate Drive Networks (Turn-on/off separate)
def create_gate_drive(drv_pin, gate_pin, ref_net):
    r_on = R_0805(value="10")
    r_off = R_0805(value="2.2k")
    d_on = D_BAT165()
    d_off = D_BAT165()
    
    # Turn-on path: drv_pin -> r_on -> gate_pin
    # Turn-off path: drv_pin -> r_off -> gate_pin
    # Diodes bypass the resistors
    drv_pin += r_on[1]
    drv_pin += d_off[1]
    
    r_on[2] += gate_pin
    d_off[2] += gate_pin
    
    drv_pin += r_off[1]
    drv_pin += d_on[1]
    
    r_off[2] += gate_pin
    d_on[2] += gate_pin

create_gate_drive(u_drv[4], q_hi[8], gnd_hs) # High side
create_gate_drive(u_drv[6], q_lo[8], gnd_ls) # Low side

# --- LLC Resonant Tank ---
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")

# Path: SW_NODE -> C_res -> L_res -> Xfmr_Pri1
Net("SW_NODE") += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6]
l_res[7,8,9,10,11,12] += xfmr[1,2,3]

# Xfmr_Pri2 connects to DC bus midpoint (SW_NODE)
xfmr[4,5,6] += Net("SW_NODE")

# Secondary Output
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

ERC()
