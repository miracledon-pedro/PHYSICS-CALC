from math import e


def show_menu():
    print("\nphysics formula calculator")
    print("a. Force (F = m * a)")
    print("b. Electromotive force (E = I * (R+r))")
    print("c. Potential Energy (PE = m * g * h)")
    print("d. Ohm's Laws (V = I * R)")
    print("e. Pressure (P = h * d * g)")
    print("f. Exit")

def force():
    m = float(input("Enter current (kg): "))
    a = float(input("Enter acceleration (m/s^2): "))
    F = m * a
    print(f"Force = {F} N")

def electromotive_force():
    I = float(input("Enter current (A): "))
    R = float(input("Enter external resistance (n): "))
    r = float(input("Enter internal resistance (n): "))
    E = I * (R+r)
    print(f"Electromotive force = {e.m.f} V")

def potential_energy():
    m = float(input("Enter mass (kg): "))
    g = 9.8 # gravitational acceleration (constant)
    h = float(input("Enter height (m): "))
    PE = m * g * h
    print(f"Potential Energy = {PE} J")

def ohms_law():
    I = float(input("Enter current (A): "))
    R = float(input("Enter external resistance (n): "))
    V = I * R
    print(f"Voltage = {V} V")

def pressure():
    s = float(input("Enter depth (m): "))
    d = float(input("Enter density (kgm^-3): "))
    g = 10 # gravitational acceleration (constant)
    P = s * d * g
    print(f"Pressure = {P} NM^-2")

def main():
    while True:
        show_menu()
        choice = input("choose a formula(a-f): ")

        if choice == "a":
           force()
        elif choice == "b":
           electromotive_force()
        elif choice == "c":
            potential_energy()
        elif choice == "d":
            ohms_law()
        elif choice == "e":
            pressure()
        elif choice == "f":
            print("Goodbye")
            break
        else:
            print("Invalid input. Try again.")

if __name__ == "__main__":
    main()            