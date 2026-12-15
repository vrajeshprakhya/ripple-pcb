from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
pwm_h = Net("PWM_H")
pwm_l = Net("PWM_L")
sw_node = Net("SW")
gnd_pri = Net("GND_PRI")
gnd_sec = Net("GND_SEC")
vdd_pri = Net("VDD_PRI")
vdd_sec = Net("VDD_SEC")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# --- Power Stage ---
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[2] += vin        # Drain
qh[3] += sw_node    # Source

ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[2] += sw_node    # Drain
ql[3] += gnd_sec    # Source

l_out = Part("test", "Inductor_power", footprint="test:Inductor_power")
l_out[1,2,3,4,5,6] += sw_node
l_out[7,8,9,10,11,12] += vout

c_out = C_film_T(value="1uF")
c_out[1] += vout
c_out[2] += gnd_sec

# --- Gate Driver ---
u_drv = Part("test", "UCC21710", footprint="test:UCC21710")
u_drv[15] += vdd_pri    # VCC
u_drv[9] += gnd_pri     # GND
u_drv[3] += gnd_pri     # COM
u_drv[10] += pwm_h      # IN+
u_drv[11] += pwm_l      # IN-
u_drv[14] += vdd_pri    # EN (High)
u_drv[5] += vdd_sec     # VDD (Secondary)
u_drv[8] += gnd_sec     # VEE

# Decoupling for Driver
c_dec_pri = C_0805(value="100nF")
c_dec_pri[1] += vdd_pri
c_dec_pri[2] += gnd_pri

c_dec_sec = C_0805(value="100nF")
c_dec_sec[1] += vdd_sec
c_dec_sec[2] += gnd_sec

# --- Isolated Power Supply ---
u_iso = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
u_iso[1] += vin         # +VIN
u_iso[2] += gnd_pri     # -VIN
u_iso[7] += vdd_sec     # +VOUT
u_iso[6] += gnd_sec     # 0V
u_iso[5] += gnd_sec     # -VOUT

# Decoupling for Isolated DC/DC Primary (Fixes missing decoupling error)
c_iso_dec = C_0805(value="100nF")
c_iso_dec[1] += vin
c_iso_dec[2] += gnd_pri

# --- Gate Drive Networks ---
def add_gate_drive(drv_pin, mos_gate_pin):
    r_on = R_0805(value="10")
    r_off = R_0805(value="4.7")
    d_off = D_SOD123()
    
    # Turn-on path
    drv_pin += r_on[1]
    r_on[2] += mos_gate_pin
    
    # Turn-off path: Driver -> Cathode(2) -> Anode(1) -> R_off -> Gate
    drv_pin += d_off[2] 
    d_off[1] += r_off[1]
    r_off[2] += mos_gate_pin

add_gate_drive(u_drv[4], qh[1]) 
add_gate_drive(u_drv[6], ql[1])

# --- Fix for Role Conflict on NC pins ---
# Assign each unused pin to a unique net to avoid role collisions on __NOCONNECT
u_drv[1] += Net("NC_AIN")
u_drv[2] += Net("NC_OC")
u_drv[7] += Net("NC_CLMPI")
u_drv[12] += Net("NC_RDY")
u_drv[13] += Net("NC_FLT")
u_drv[16] += Net("NC_APWM")

ERC()
