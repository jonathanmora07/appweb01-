from modelo.conexion.dao.producto_dao import ProductoDAO


def main():
    dao = ProductoDAO()
    clave_prueba = "TST001"

    print("=== 1. CONSULTAR PRODUCTOS ACTUALES ===")
    productos = dao.consultar()
    for p in productos:
        print(p)

    print("\n=== 2. INSERTAR PRODUCTO CON CAMPO VACÍO (PRUEBA DE AVISO) ===")
    aviso_vacio = dao.insertar("", "Producto inválido", "PZA", 10.50, 5)
    print("Aviso BD:", aviso_vacio)

    print("\n=== 3. INSERTAR PRODUCTO VÁLIDO ===")
    aviso_ins = dao.insertar(clave_prueba, "Producto de Prueba DAO", "PZA", 125.50, 15)
    print("Aviso BD:", aviso_ins)

    print("\n=== 4. BUSCAR PRODUCTO INSERTADO ===")
    encontrado = dao.buscar(clave_prueba)
    print("Encontrado:", encontrado)

    print("\n=== 5. MODIFICAR PRODUCTO ===")
    aviso_mod = dao.modificar(clave_prueba, "Producto Prueba Modificado", "CAJA", 250.00, 30)
    print("Aviso BD:", aviso_mod)
    print("Después de modificar:", dao.buscar(clave_prueba))

    print("\n=== 6. ELIMINAR PRODUCTO DE PRUEBA ===")
    aviso_del = dao.eliminar(clave_prueba)
    print("Aviso BD:", aviso_del)
    print("Búsqueda tras eliminar:", dao.buscar(clave_prueba))


if __name__ == "__main__":
    main() 