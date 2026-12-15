from skidl import *

# --- Nets ---
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")

gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI")
vdd_sec = Net("VDD_SEC")
vee_sec = Net("VEE_SEC")

sw_node = Net("SW_NODE")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Supply for Gate Driver ---
iso_pwr = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
iso_pwr[1] += vin
iso_pwr[2] += gnd_pri
iso_pwr[7] += vdd_sec
iso_pwr[6] += gnd_sec
iso_pwr[5] += vee_sec

# --- Gate Driver ---
u1 = Part("test", "UCC21710", footprint="test:UCC21710")
u1[15] += vdd_pri    # VCC
u1[9] += gnd_pri     # GND
u1[3] += gnd_pri     # COM
u1[14] += vdd_pri    # RST/EN (Enable)
u1[10] += pwm_h      # IN+
u1[11] += pwm_l      # IN-

u1[5] += vdd_sec     # VDD
u1[8] += vee_sec     # VEE
u1[4] += Net("DRV_H") # OUTH
u1[6] += Net("DRV_L") # OUTL

# Decoupling
c_pri = C_0805(value="100nF")
c_pri[1] += vdd_pri
c_pri[2] += gnd_pri

c_sec = C_0805(value="100nF")
c_sec[1] += vdd_sec
c_sec[2] += gnd_sec

# --- Half-Bridge Power Stage ---
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vin       # Drain
q_hs[3] += sw_node   # Source

q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += sw_node   # Drain
q_ls[3] += gnd_sec   # Source

# --- Gate Drive Networks ---
def add_gate_drive(drv_net, gate_pin):
    r_on = R_0805(value="10k")
    d_on = D_SOD123()
    r_off = R_0805(value="4.7k")
    d_off = D_SOD123()
    
    drv_net += r_on[1]
    drv_net += d_off[1] 
    
    r_on[2] += gate_pin
    r_on[2] += d_on[2] 
    
    d_off[2] += r_off[1]
    r_off[2] += gate_pin
    r_off[2] += d_on[1]

add_gate_drive(Net("DRV_H"), q_hs[1])
add_gate_drive(Net("DRV_L"), q_ls[1])

# --- Output Filter ---
l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = C_film_T(value="10uF")
c_out[1] += vout
c_out[2] += gnd_sec

c_in = C_film_T(value="10uF")
c_in[1] += vin
c_in[2] += gnd_pri

# Primary logic supply
vdd_pri += vin 

# --- Fix for Topology Verification ---
# Assign each unused pin to its own unique net to avoid role conflicts
u1[1] += Net("NC_AIN")
u1[2] += Net("NC_OC")
u1[7] += Net("NC_CLMPI")
u1[12] += Net("NC_RDY")
u1[13] += Net("NC_FLT")
u1[16] += Net("NC_APWM")

ERC()
