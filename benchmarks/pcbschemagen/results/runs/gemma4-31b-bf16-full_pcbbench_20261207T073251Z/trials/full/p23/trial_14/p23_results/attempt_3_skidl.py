from skidl import *

# --- Nets ---
vin = Net("VIN")
gnd_pri = Net("GND_PRI")
vdd_pri = Net("VDD_PRI")

# PWM Inputs
pwm_1h = Net("PWM_1_H")
pwm_1l = Net("PWM_1_L")
pwm_2h = Net("PWM_2_H")
pwm_2l = Net("PWM_2_L")

# Output Nodes
vsw_1 = Net("VSW_1")
vsw_2 = Net("VSW_2")

# --- Templates ---
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Primary Power Supply (Buck) ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin
u_buck[1] += gnd_pri
u_buck[5] += NC 

# Fix: BOOT pin needs a capacitor to SW, not a direct connection
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]
c_boot[2] += u_buck[2]

# Fix: Decoupling on buck_vin
c_vin_dec = C_0805(value="100nF")
c_vin_dec[1] += vin
c_vin_dec[2] += gnd_pri

l_buck = Part("test", "L", value="10uH", footprint="test:L_0805")
l_buck[1] += u_buck[2]
l_buck[2] += vdd_pri

c_out_buck = C_0805(value="100uF")
c_out_buck[1] += vdd_pri
c_out_buck[2] += gnd_pri

r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="10k")
r_fb1[1] += vdd_pri
r_fb1[2] += u_buck[4]
r_fb2[1] += u_buck[4]
r_fb2[2] += gnd_pri

# --- Leg Construction Function ---
def create_leg(pwm_h, pwm_l, v_top, v_bot, leg_id):
    # Isolation Domains
    gnd_hs = Net(f"GND_HS_{leg_id}")
    gnd_ls = Net(f"GND_LS_{leg_id}")
    
    # MOSFETs
    q_h = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_l = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
    q_h[2] += v_top
    q_h[3] += gnd_hs
    q_l[2] += gnd_hs
    q_l[3] += v_bot
    
    # Drivers
    u_h = Part("test", "UCC21710", footprint="test:UCC21710")
    u_l = Part("test", "UCC21710", footprint="test:UCC21710")
    
    for u in [u_h, u_l]:
        u[15] += vdd_pri
        u[9] += gnd_pri
        u[14] += vdd_pri
        # Explicitly mark all unused pins as NC to avoid role conflicts
        u[1] += NC
        u[2] += NC
        u[7] += NC
        u[12] += NC
        u[13] += NC
        u[16] += NC
        
    u_h[10] += pwm_h
    u_h[11] += gnd_pri
    u_l[10] += pwm_l
    u_l[11] += gnd_pri
    
    # Isolated DC/DCs
    iso_h = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    iso_l = Part("test", "MGJ2D121505SC", footprint="test:MGJ2D121505SC")
    
    iso_h[1] += vdd_pri
    iso_h[2] += gnd_pri
    iso_h[7] += u_h[5] # VDD
    iso_h[6] += gnd_hs # 0V
    iso_h[5] += u_h[8] # VEE
    
    iso_l[1] += vdd_pri
    iso_l[2] += gnd_pri
    iso_l[7] += u_l[5] # VDD
    iso_l[6] += gnd_ls # 0V
    iso_l[5] += u_l[8] # VEE
    
    # Decoupling
    c_h = C_0805(value="100nF")
    c_h[1] += u_h[5]
    c_h[2] += gnd_hs
    
    c_l = C_0805(value="100nF")
    c_l[1] += u_l[5]
    c_l[2] += gnd_ls
    
    u_h[3] += gnd_hs
    u_l[3] += gnd_ls
    
    # Gate paths (Turn-on/Turn-off separation)
    # High Side
    r_on_h = R_0805(value="10"); d_on_h = D_BAT165()
    u_h[4] += r_on_h[1]; r_on_h[2] += q_h[1]
    u_h[4] += d_on_h[1]; d_on_h[2] += q_h[1]
    r_off_h = R_0805(value="4.7"); d_off_h = D_BAT165()
    u_h[6] += r_off_h[1]; r_off_h[2] += q_h[1]
    u_h[6] += d_off_h[1]; d_off_h[2] += q_h[1]
    
    # Low Side
    r_on_l = R_0805(value="10"); d_on_l = D_BAT165()
    u_l[4] += r_on_l[1]; r_on_l[2] += q_l[1]
    u_l[4] += d_on_l[1]; d_on_l[2] += q_l[1]
    r_off_l = R_0805(value="4.7"); d_off_l = D_BAT165()
    u_l[6] += r_off_l[1]; r_off_l[2] += q_l[1]
    u_l[6] += d_off_l[1]; d_off_l[2] += q_l[1]
    
    return gnd_hs

# --- Instantiate Bridge ---
vsw_1 += create_leg(pwm_1h, pwm_1l, vin, gnd_pri, "1")
vsw_2 += create_leg(pwm_2h, pwm_2l, vin, gnd_pri, "2")

ERC()
