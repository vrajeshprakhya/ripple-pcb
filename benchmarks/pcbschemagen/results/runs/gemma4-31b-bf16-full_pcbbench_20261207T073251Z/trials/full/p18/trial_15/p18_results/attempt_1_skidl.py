from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
v_aux = Net("V_AUX") # 12V for DC/DC primary
vdd_drv = Net("VDD_DRV") # Isolated VDD
vee_drv = Net("VEE_DRV") # Isolated VEE

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 1. Auxiliary Power Supply (Step down VIN to 12V for DC/DC)
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[2] += v_aux
u_buck[5] += NC # EN floating = enabled
u_buck[6] += NC # BOOT handled internally or not needed for this simple setup
u_buck[4] += R_0805(value="10k")[1] # Simple FB divider to set 12V
R_0805(value="10k")[1] += u_buck[4] # This is a placeholder for FB logic
# Correcting FB: Vout = 0.6V * (1 + R1/R2). For 12V: R1=19k, R2=1k.
# Using E24: R1=22k, R2=1.2k approx.
fb_r1 = R_0805(value="22k")
fb_r2 = R_0805(value="1k")
v_aux += fb_r1[1]
fb_r1[2] += u_buck[4]
fb_r2[1] += u_buck[4]
fb_r2[2] += gnd_pri

c_buck_dec = C_0805(value="100nF")
c_buck_dec[1] += v_aux
c_buck_dec[2] += gnd_pri

# 2. Isolated DC/DC for Gate Driver
u_iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso_pwr[1] += v_aux
u_iso_pwr[2] += gnd_pri
u_iso_pwr[7] += vdd_drv
u_iso_pwr[6] += gnd_sec
u_iso_pwr[5] += vee_drv

# 3. Isolated Gate Driver
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += v_aux # VCC primary
u_drv[9] += gnd_pri # GND primary
u_drv[3] += gnd_pri # COM primary
u_drv[14] += v_aux # RST/EN high
u_drv[5] += vdd_drv # VDD secondary
u_drv[8] += vee_drv # VEE secondary
u_drv[10] += pwm_h # IN+
u_drv[11] += pwm_l # IN-
u_drv[1] += NC
u_drv[2] += NC
u_drv[7] += NC
u_drv[12] += NC
u_drv[13] += NC
u_drv[16] += NC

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

# 5. Gate Resistor Structures (Turn-on/Turn-off separate)
# Low-side Gate
r_ls_on = R_0805(value="10k")
r_ls_off = R_0805(value="4.7k")
d_ls_on = Part("test", "D", footprint="test:D_SOD123")
d_ls_off = Part("test", "D", footprint="test:D_SOD123")

u_drv[6] += r_ls_on[1] # OUTL
r_ls_on[2] += q_ls[1]
u_drv[6] += d_ls_off[1] # Anode to driver
d_ls_off[2] += r_ls_off[1] # Cathode to R_off
r_ls_off[2] += q_ls[1]
# Anti-parallel diode for turn-on
d_ls_on[1] += q_ls[1]
d_ls_on[2] += r_ls_on[1]

# High-side Gate
r_hs_on = R_0805(value="10k")
r_hs_off = R_0805(value="4.7k")
d_hs_on = Part("test", "D", footprint="test:D_SOD123")
d_hs_off = Part("test", "D", footprint="test:D_SOD123")

u_drv[4] += r_hs_on[1] # OUTH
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
