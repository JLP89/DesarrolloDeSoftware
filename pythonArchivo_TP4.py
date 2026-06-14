#--TP N2_Puchet Leandro Javier   ---- CONCEPTOS DE DESARROLLO DE SOFTWARE --

registros = [
    ('2025-09-01', '08:14', 'jgarcia', '192.168.1.45', 'EXITOSO'),
    ('2025-09-01', '08:15', 'jgarcia', '192.168.1.45', 'FALLIDO'),
    ('2025-09-01', '08:16', 'jgarcia', '192.168.1.45', 'FALLIDO'),
    ('2025-09-01', '08:17', 'jgarcia', '192.168.1.45', 'FALLIDO'),
    ('2025-09-01', '09:02', 'mlopez', '10.0.0.22',    'EXITOSO'),
    ('2025-09-01', '23:47', 'admin',   '203.0.113.77', 'FALLIDO'),
    ('2025-09-01', '23:48', 'admin',   '203.0.113.77', 'FALLIDO'),
    ('2025-09-01', '23:49', 'admin',   '203.0.113.77', 'FALLIDO'),
    ('2025-09-01', '23:50', 'admin',   '203.0.113.77', 'FALLIDO'),
    ('2025-09-01', '23:58', 'rperez',  '10.0.0.5',    'EXITOSO'),
]


# -- Contar intentos exitosos y fallidos
def contar_intentos(registros):
    exitosos = 0
    fallidos = 0
    for i in range(len(registros)):
        if registros[i][4] == 'EXITOSO':
            exitosos += 1
        else:
            fallidos += 1
    return exitosos, fallidos


# -- Obtener conjunto de usuarios (sin repeticion)
def obtener_usuarios(registros):
    usuarios = set()
    for i in range(len(registros)):
        usuarios.add(registros[i][2])
    return usuarios


# -- Obtener usuarios con al menos un intento fallido
def usuarios_con_fallo(registros):
    con_fallo = set()
    for i in range(len(registros)):
        if registros[i][4] == 'FALLIDO':
            con_fallo.add(registros[i][2])
    return con_fallo


# -- Obtener registros exitosos
def obtener_exitosos(registros):
    exitosos = []
    for i in range(len(registros)):
        if registros[i][4] == 'EXITOSO':
            exitosos.append(registros[i])
    return exitosos


# -- Buscar resumen de un usuario ingresado por teclado
def buscar_usuario(registros, nombre):
    nombre = nombre.strip()
    if nombre == '':
        print('ERROR: Debe ingresar un nombre de usuario.')
        return
    encontrado = False
    exitosos = 0
    fallidos = 0
    for i in range(len(registros)):
        if registros[i][2] == nombre:
            encontrado = True
            if registros[i][4] == 'EXITOSO':
                exitosos += 1
            else:
                fallidos += 1
    if not encontrado:
        print('Usuario "' + nombre + '" no encontrado en los registros.')
    else:
        print('Resumen del usuario: ' + nombre)
        print(' Intentos exitosos: ', exitosos)
        print(' Intentos fallidos: ', fallidos)


# =====================================================
# Programa principal

# 1 - Cantidad de intentos exitosos y fallidos
cantidad_de_exitosos, cantidad_de_fallidos = contar_intentos(registros)
print('  Cantidad de intentos:  ')
print(' Exitosos: ', cantidad_de_exitosos)
print(' Fallidos: ', cantidad_de_fallidos)

# 2 - Conjunto de usuarios (sin repeticion)
print('\n  Conjunto de usuarios:  ')
print(obtener_usuarios(registros))

# 3 - Usuarios con al menos un intento fallido
print('\n  Usuarios con al menos un intento fallido:  ')
print(usuarios_con_fallo(registros))

# 4 - Intentos exitosos
print('\n  Intentos exitosos:  ')
lista_exitosos = obtener_exitosos(registros)
for i in range(len(lista_exitosos)):
    r = lista_exitosos[i]
    print('Fecha:', r[0], '| Hora:', r[1], '| Usuario:', r[2], '| IP:', r[3], '| Resultado:', r[4])

# 5 - Busqueda de usuario por teclado
print('\n  Busqueda de usuario:  ')
nombre_ingresado = input('Ingrese el nombre de usuario a consultar: ')
buscar_usuario(registros, nombre_ingresado)
