
class Cliente:
    def __init__(self, dni, nombre, direccion, telefono, correoElecton, clientePreferente):
        self.dni = dni
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.correoElecton = correoElecton
        self.clientePreferente = clientePreferente

    def verCliente(self):
        return f"""Cliente{self.dni}, {self.nombre}, {self.direccion}, {self.telefono}, {self.correoElecton}, {self.clientePreferente}"""

class baseClientes:
    def __init__(self):
        self.listaClientes = []

    def registrarCliente(self, cliente):
        self.listaClientes.append(cliente)

    def actualizarCliente(self):
        pass

    def eliminarCliente(self, dni):
        for cliente in self.listaClientes:
            if cliente.dni == dni:
                self.listaClientes.remove(cliente)

    def visualizarClientes(self):
        for cliente in self.listaClientes:
            print(cliente.verCliente())

    def busquedaCliente(self, nombre):
        for cliente in self.listaClientes:
            if cliente.nombre == nombre:
                print(cliente.verCliente())

def menu():
    while True:
        print("(1) Añadir Cliente")
        print("(2) Buscar Cliente")
        print("(3) Actualizar Cliente")
        print("(4) Eliminar Cliente")
        print("(5) Listar todos los Clientes")
        print("(6) Terminar")

        try: 
            opcion = int(input("Ingrese una opción: "))
            match opcion:
                case 1:
                    pass
                case 6:
                    print("Gracias por su visita...")
                    break
                case _:
                    print("Opción no válida. Intente nuevamente.")
        except ValueError:
            print("Error: Ingrese un número válido.")

if __name__ == "__main__":
    menu()

    

    