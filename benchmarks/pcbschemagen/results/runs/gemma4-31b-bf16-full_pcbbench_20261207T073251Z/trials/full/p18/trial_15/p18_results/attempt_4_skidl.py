from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
v_aux = Net("V_AUX")      # Buck output
vdd_drv = Net("VDD_DRV")  # Isolated driver supply
vee_drv = Net("VEE_DRV")  # Isolated driver negative rail

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Auxiliary Power Supply (Proper Buck Circuit)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri

# Decoupling for buck_vin
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vin
c_buck_vin[2] += gnd_pri

# Buck Power Stage: SW -> Inductor -> V_AUX
l_buck = Part("test", "L", value="4.7uH", footprint="test:L_0805")
u_buck[2] += l_buck[1]
l_buck[2] += v_aux

# Buck Output Capacitor
c_buck_out = C_0805(value="10uF")
c_buck_out[1] += v_aux
c_buck_out[2] += gnd_pri

# Feedback divider for V_AUX (set to ~12V)
fb_r1 = R_0805(value="22k")
fb_r2 = R_0805(value="1k")
v_aux += fb_r1[1]
fb_r1[2] += u_buck[4]
fb_r2[1] += u_buck[4]
fb_r2[2] += gnd_pri

# Handle unused pins individually to avoid role conflicts
u_buck[5] += Net("NC_BUCK_EN")
u_buck[6] += Net("NC_BUCK_BOOT")

# 2. Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += v_aux
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_drv
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += vee_drv

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += v_aux    # VCC primary
u_drv[9] += gnd_pri   # GND primary
u_drv[3] += gnd_pri   # COM primary
u_drv[14] += v_aux    # RST/EN high
u_drv[5] += vdd_drv   # VDD secondary
u_drv[8] += vee_drv   # VEE secondary
u_drv[10] += pwm_h    # IN+
u_drv[11] += pwm_l    # IN-

# Handle unused pins individually
u_drv[1] += Net("NC_DRV_1")
u_drv[2] += Net("NC_DRV_2")
u_drv[7] += Net("NC_DRV_7")
u_drv[12] += Net("NC_DRV_12")
u_drv[13] += Net("NC_DRV_13")
u_drv[16] += Net("NC_DRV_16")

c_drv_vcc = C_0805(value="100nF")
c_drv_vcc[1] += v_aux
c_drv_vcc[2] += gnd_pri

c_drv_vdd = C_0805(value="100nF")
c_drv_vdd[1] += vdd_drv
c_drv_vdd[2] += gnd_sec

# 4. Power Stage
l_boost = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_boost[1,2,3,4,5,6] += vin
l_boost[7,8,9,10,11,12] += sw_node

# Low-side MOSFET
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node
q_ls[3] += gnd_sec

# High-side MOSFET
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vout
q_hs[3] += sw_node

# 5. Gate Resistor Structures
# Low-side Gate (Driver pin 6 -> OUTL)
r_ls_on = R_0805(value="10k")
r_ls_off = R_0805(value="4.7k")
d_ls_on = Part("test", "D", footprint="test:D_SOD123")
d_ls_off = Part("test", "D", footprint="test:D_SOD123")

u_drv[6] += r_ls_on[1]
r_ls_on[2] += q_ls[1]
u_drv[6] += d_ls_off[1]
d_ls_off[2] += r_ls_off[1]
r_ls_off[2] += q_ls[1]
d_ls_on[1] += q_ls[1]
d_ls_on[2] += r_ls_on[1]

# High-side Gate (Driver pin 4 -> OUTH)
r_hs_on = R_0805(value="10k")
r_hs_off = R_0805(value="4.7k")
d_hs_on = Part("test", "D", footprint="test:D_SOD123")
d_hs_off = Part("test", "D", footprint="test:D_SOD123")

u_drv[4] += r_hs_on[1]
r_hs_on[2] += q_hs[1]
u_drv[4] += d_hs_off[1]
d_hs_off[2] += r_hs_off[1]
r_hs_off[2] += q_hs[1]
d_hs_on[1] += q_hs[1]
d_hs_on[2] += r_hs_on[1]

# 6. Bulk Capacitors
c_in = Part("test", "C_film", footprint="test:C_film")
c_in[1] += vin
c_in[2] += gnd_pri

c_out = Part("test", "C_film", footprint="test:C_film")
c_out[1] += vout
c_out[2] += gnd_sec

ERC()
