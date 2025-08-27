# 1. Material Properties

materials = {
"steel": 200*10**9,
"aluminum": 69*10**9,
"wood": 10*10**9,
"concrete": 25*10**9
}

# 2. Moment of Inertia (Rectangular Section)

def moment_of_inertia(b, h):
    return (b * h**3) / 12

# 3. Deflection Formulas

def simply_supported_point_load(L, P, E, I):

    return (P*L**3)/(48*E*I)
def cantilever_point_load(L, P, E, I):

    return (P*L**3)/(3*E*I)
def simply_supported_udl(L, w, E, I):

    return (5*w*L**4)/(384*E*I)
def cantilever_udl(L, w, E, I):

    return (w*L**4)/(8*E*I)

# 4. Main Program

def main():
    print("Real-life Beam Deflection Calculator")
# 1. Select Material
    print("\nChoose material:")
    # enumerate used to get both index value and and key from materials
    for i, mat in enumerate(materials):
        print(f"{i + 1}. {mat}")
    mat_choice = int(input("Enter material number: "))
    mat_name = list(materials.keys())[mat_choice - 1]
    E = materials[mat_name]
    print(f"Selected Material: {mat_name} (E = {E} Pa)")
# 2. Input Cross Section
    print("\nEnter cross-section dimensions (rectangle):")
    b = float(input("Width (in meters): "))
    h = float(input("Height (in meters): "))
    I = moment_of_inertia(b, h)
    print(f"Moment of Inertia I = {I} m⁴")
# 3. Beam Setup
    L = float(input("\nEnter beam length (m): "))
    print("\nSelect loading condition:")
    print("1. Simply Supported Beam with Point Load")
    print("2. Cantilever Beam with Point Load")
    print("3. Simply Supported Beam with UDL")
    print("4. Cantilever Beam with UDL")
    choice = int(input("Enter choice (1-4): "))
# # X positions from 0 to L
#     x_values = [i * L / 100 for i in range(1,100)]
# 4. Load Input and Deflection Calculation
    y = []
    if choice == 1:
        P = float(input("Enter point load (N): "))

        y=simply_supported_point_load(L, P, E, I)
    elif choice == 2:
        P = float(input("Enter point load (N): "))
        y = [cantilever_point_load(L, P, E, I) ]
    elif choice == 3:
        w = float(input("Enter UDL load (N/m): "))
        y = [simply_supported_udl(L, w, E, I) ]
    elif choice == 4:
        w = float(input("Enter UDL load (N/m): "))
        y = [cantilever_udl(L, w, E, I) ]
    else:
        print("Invalid loading choice.")
        return
    if not y:
        print("Deflection data was not calculated properly.")
        return

    print(y)

if __name__=="__main__":
    main()






