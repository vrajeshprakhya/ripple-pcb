from skidl import *

# Nets
vin = Net("VIN")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# Power Rails
vcc_12v = Net("VCC_12V") 
gnd_pri = Net("GND_PRI")
vdd_drv = Net("VDD_DRV")
vee_drv = Net("VEE_DRV")
gnd_drv = Net("GND_DRV")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Isolated Power Supply for Gate Driver
iso_dcdc = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_dcdc[1] += vcc_12v
iso_dcdc[2] += gnd_pri
iso_dcdc[7] += vdd_drv
iso_dcdc[6] += gnd_drv
iso_dcdc[5] += vee_drv

# 2. Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vcc_12v
u_drv[9] += gnd_pri
u_drv[10] += pwm_h
u_drv[11] += pwm_l
u_drv[14] += vcc_12v # Enable
u_drv[5] += vdd_drv
u_drv[8] += vee_drv
u_drv[3] += gnd_drv

# Decoupling for Driver
c_drv_vcc = C_0805(value="100nF")
c_drv_vcc[1] += vcc_12v
c_drv_vcc[2] += gnd_pri
c_drv_vdd = C_0805(value="100nF")
c_drv_vdd[1] += vdd_drv
c_drv_vdd[2] += gnd_drv

# 3. Half-Bridge MOSFETs
q_hi = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_lo = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hi[2] += vin
q_lo[3] += gnd_drv
sw_node = Net("SW_NODE")
q_hi[3] += sw_node
q_lo[2] += sw_node

# 4. Gate Drive Circuitry (Separate Turn-on/off)
def add_gate_drive(drv_pin, mos_gate):
    r_on = R_0805(value="10")
    r_off = R_0805(value="2.2")
    d_on = Part("test", "D", footprint="test:BAT165") 
    d_off = Part("test", "D", footprint="test:BAT165") 
    
    drv_pin += r_on[1]
    r_on[2] += mos_gate
    drv_pin += r_off[1]
    r_off[2] += mos_gate
    
    d_on[1] += mos_gate
    d_on[2] += drv_pin
    d_off[1] += drv_pin
    d_off[2] += mos_gate

add_gate_drive(u_drv[4], q_hi[1]) 
add_gate_drive(u_drv[6], q_lo[1]) 

# 5. LLC Resonant Tank
c_res = Part("test", "C_film", footprint="test:C_film")
l_res = Part("test", "Inductor_power", footprint="test:Inductor_power")

sw_node += c_res[1]
c_res[2] += l_res[1,2,3,4,5,6] 
l_res[7,8,9,10,11,12] += Net("T_PRI_1") 

# 6. Transformer
xfmr = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
xfmr[1,2,3] += Net("T_PRI_1")
xfmr[4,5,6] += gnd_drv 
xfmr[7,8,9] += vsw_1
xfmr[10,11,12] += vsw_2

# 7. Logic Power (Buck)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vcc_12v 
u_buck[1] += gnd_pri
u_buck[2] += Net("BUCK_SW")
u_buck[6] += Net("BUCK_SW") # BOOT connected to SW

# Feedback and Load resistors properly terminated
r_fb = R_0805(value="10k")
u_buck[4] += r_fb[1]
r_fb[2] += gnd_pri

r_load = R_0805(value="1k")
u_buck[2] += r_load[1]
r_load[2] += gnd_pri

c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += vcc_12v
c_buck_dec[2] += gnd_pri

# Fix NC issues by creating unique nets for each unused pin to avoid role conflicts
u_drv[1] += Net("NC_AIN")
u_drv[2] += Net("NC_OC")
u_drv[7] += Net("NC_CLMPI")
u_drv[12] += Net("NC_RDY")
u_drv[13] += Net("NC_FLT")
u_drv[16] += Net("NC_APWM")
u_buck[5] += Net("NC_EN")

ERC()
