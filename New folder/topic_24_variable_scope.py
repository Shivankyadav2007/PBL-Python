# Global Scope
x = 15

def outer():
    # Enclosing Scope
    y = 25
    
    def inner():
        # Local Scope
        z = 35
        print(f"Local: {z}, Enclosing: {y}, Global: {x}")
    
    inner()
    print(f"Enclosing: {y}, Global: {x}")

outer()
print(f"Global: {x}")

# LEGB Rule: Local, Enclosing, Global, Built-in
