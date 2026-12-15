from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW_NODE")

# Ground Domains
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")

# Power Rails
vdd_pri = Net("VDD_PRI") 
vdd_sec = Net("VDD_SEC") 
vee_sec = Net("VEE_SEC") 

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Stage ---
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
l1[1,2,3,4,5,6] += vin
l1[7,8,9,10,11,12] += sw_node

q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

q_hs[2] += vout      # Drain
q_hs[3] += sw_node   # Source

q_ls[2] += sw_node   # Drain
q_ls[3] += gnd_sec   # Source

# Output Capacitor - Fixed connection for topology verification
cout = Part("test", "C_film", footprint="test:C_film")
cout[1] += vout
cout[2] += gnd_sec

# --- Isolated Power Supply ---
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vdd_pri
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

c_iso_pri = C_0805(value="100nF")
c_iso_pri[1] += vdd_pri
c_iso_pri[2] += gnd_pri

c_iso_sec = C_0805(value="1uF")
c_iso_sec[1] += vdd_sec
c_iso_sec[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri
u_drv[9] += gnd_pri
u_drv[3] += gnd_pri 
u_drv[14] += vdd_pri 
u_drv[10] += pwm_h  
u_drv[11] += pwm_l  

u_drv[5] += vdd_sec
u_drv[8] += vee_sec

# Fix: Assign unused pins to unique nets to avoid role conflict on NC
u_drv[1] += Net("NC_AIN")
u_drv[2] += Net("NC_OC")
u_drv[7] += Net("NC_CLMPI")
u_drv[12] += Net("NC_RDY")
u_drv[13] += Net("NC_FLT")
u_drv[16] += Net("NC_APWM")

c_drv_pri = C_0805(value="100nF")
c_drv_pri[1] += vdd_pri
c_drv_pri[2] += gnd_pri

c_drv_sec = C_0805(value="100nF")
c_drv_sec[1] += vdd_sec
c_drv_sec[2] += gnd_sec

# --- Gate Drive Networks (Separate Turn-on/off) ---
def create_gate_drive(drv_pin, mos_gate_pin):
    r_on = R_0805(value="10")
    d_on = D_SOD123()
    r_off = R_0805(value="4.7")
    d_off = D_SOD123()
    
    drv_pin += r_on[1]
    drv_pin += r_off[1]
    
    r_on[2] += d_on[1] 
    r_off[2] += d_off[2] 
    
    d_on[2] += mos_gate_pin 
    d_off[1] += mos_gate_pin 

create_gate_drive(u_drv[4], q_hs[1]) 
create_gate_drive(u_drv[6], q_ls[1]) 

# Pull-down resistors
r_pd_hs = R_0805(value="10k")
r_pd_hs[1] += q_hs[1]
r_pd_hs[2] += sw_node

r_pd_ls = R_0805(value="10k")
r_pd_ls[1] += q_ls[1]
r_pd_ls[2] += gnd_sec

ERC()
