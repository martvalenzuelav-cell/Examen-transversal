peliculas={
 'P101':['Luz de Otoño','drama',110,'B','Español',False],
 'P102':['Noche Neón','acción',125,'C','Ingles',True],
 'P103':['Planeta Agua','documental',90,'A','Español',False],
 'P104':['Risa Total','comedia',105,'A','Español',True],
 'P105':['Código Zero','thriller',118,'C','Ingles',True],
 'P106':['Viaje Lunar','ciencia ficción',132,'B','Ingles',False]
}
cartelera={
 'P101':[5990,40],
 'P102':[7990,0],
 'P103':[4990,25],
 'P104':[6990,12],
 'P105':[8990,8],
 'P106':[7490,3]
}

def leer_opcion():
    while True:
        try:
            op=int(input("Ingrese opción: "))
            if 1<=op<=6:return op
            print("Debe seleccionar una opción válida")
        except:
            print("Debe seleccionar una opción válida")

def buscar_codigo(c):
    return c.upper() in peliculas

def cupos_genero(g):
    total=0
    for cod,dat in peliculas.items():
        if dat[1].lower()==g.lower():
            total+=cartelera[cod][1]
    print("El total de cupos disponibles es:",total)

def busqueda_precio(pmin,pmax):
    lista=[]
    for cod,dat in cartelera.items():
        if pmin<=dat[0]<=pmax and dat[1]>0:
            lista.append(f"{peliculas[cod][0]}--{cod}")
    lista.sort()
    if lista: print("Las películas encontradas son:",lista)
    else: print("No hay películas en ese rango de precios.")

def actualizar_precio(c,p):
    c=c.upper()
    if buscar_codigo(c):
        cartelera[c][0]=p
        return True
    return False

def agregar_pelicula(c,t,g,d,cl,i,e3d,p,cu):
    c=c.upper()
    if buscar_codigo(c): return False
    peliculas[c]=[t,g,d,cl,i,e3d]
    cartelera[c]=[p,cu]
    return True

def eliminar_pelicula(c):
    c=c.upper()
    if buscar_codigo(c):
        del peliculas[c]
        del cartelera[c]
        return True
    return False

def txt(x): return x.strip()!=""
def clas(x): return x in("A","B","C")
def pos(x): return x>0
def cup(x): return x>=0
def sn(x): return x.lower() in("s","n")

while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    op=leer_opcion()
    if op==1:
        cupos_genero(input("Ingrese género a consultar: "))
    elif op==2:
        while True:
            try:
                a=int(input("Ingrese precio mínimo: "))
                b=int(input("Ingrese precio máximo: "))
                if a<=b and a>=0: break
            except:
                print("Debe ingresar valores enteros")
        busqueda_precio(a,b)
    elif op==3:
        while True:
            c=input("Código: ")
            p=int(input("Nuevo precio: "))
            print("Precio actualizado" if actualizar_precio(c,p) else "El código no existe")
            if input("¿Desea actualizar otro precio (s/n)? ").lower()=="n": break
    elif op==4:
        c=input("Código: ");t=input("Título: ");g=input("Género: ")
        d=int(input("Duración: "));cl=input("Clasificación: ").upper()
        i=input("Idioma: ");e=input("¿Es 3D? (s/n): ").lower()
        p=int(input("Precio: "));cu=int(input("Cupos: "))
        if all([txt(c),txt(t),txt(g),pos(d),clas(cl),txt(i),sn(e),pos(p),cup(cu)]):
            print("Película agregada" if agregar_pelicula(c,t,g,d,cl,i,e=="s",p,cu) else "El código ya existe")
        else:
            print("Datos inválidos.")
    elif op==5:
        print("Película eliminada" if eliminar_pelicula(input("Código: ")) else "El código no existe")
    else:
        print("Programa finalizado.")
        break