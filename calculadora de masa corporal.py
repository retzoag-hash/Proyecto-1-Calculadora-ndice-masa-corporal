print("############################### CALCULADORA DE MASA CORPOLAR ###########################")
personas = int(input("numero de personas: "))
while personas > 0:
    opcion = input("Presione Enter para continuar o escribe 'no'para terminar: ")
    if opcion.lower() == "no":
        print("Filalizado")
        break


    nombre = input("\nIngrese Su Nombre: ")
    apellidos = input("Ingresa Tus Apellidos: ")
    edad = int(input("Ingresa Tu Edad: "))
    if (edad < 18):
         print("\nUsted Es Menor De Edad")
         continue
    else:
         print("Es Mayor De Edad puede continuar: ")
    
    estatura = float(input("ingrsa Tu Estatura: ")) 
    masa = float(input("Ingrese Su Peso En Kilogramos: "))
    IMC = masa / estatura ** 2 
 
 
    print(f'\nHola {nombre},Estan Correctos Sus datos:' )
    print(f"\nNombre: {nombre} {apellidos}\n Edad: {edad} Años\n Estatura: {estatura} Metros\n Peso en: {masa} kilogramos\n")


    datos = input("son sus datos correctos si/no : ")
    datos_correctos = "si"
    datos_incorrectos = "no"
    if datos == datos_incorrectos:
       print("vuelva a ingresar sus datos: ")
    if datos == datos_correctos:
        print("este es su masa corporal: ")
        print( str(IMC) )
        if IMC >= 0 and IMC <= 15.99 :
         print("delgades extrema")
        elif IMC >= 16.00 and IMC <= 16.99:
         print( "Delgada moderada" )
        elif IMC >= 17.00 and IMC <= 18.49:
         print( "bajo de peso" )    
        elif IMC >= 18.50 and IMC <= 24.99:    
         print( "Peso Normal")
        elif IMC >= 25.00 and IMC <= 29.99:
         print("Sobre Peso")
        elif IMC >= 30.00 and IMC <= 34.99:
         print( "Obesidad Leve")
        elif IMC >= 35.00 and IMC <= 39.99:
         print( "Obesidad Mediana")
        elif IMC >= 40:
         print("Obecidad Morvida")
      
      
        personas -= 1
print("\n####################### PROCESO TERMINADO ###########################################")
