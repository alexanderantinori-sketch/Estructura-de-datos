
Proceso corrección Masiva

    // Declaración de variables y arreglos
    Definir i, j Como Entero
    Definir nombreMujer, nombreVaron Como Cadena

    // Definimos los tamaños (puedes ajustarlos)
    Dimension ListaMujeres[3,2]   // [nombre, estado civil]
    Dimension ListaVarones[3,2]
    Dimension ListaCasamientos[2,2] // [nombre mujer, nombre varón]

    // Cargamos datos de ejemplo
    ListaMujeres[1,1] <- "Ana"
    ListaMujeres[1,2] <- "Soltera"
    ListaMujeres[2,1] <- "María"
    ListaMujeres[2,2] <- "Soltera"
    ListaMujeres[3,1] <- "Lucía"
    ListaMujeres[3,2] <- "Soltera"

    ListaVarones[1,1] <- "Carlos"
    ListaVarones[1,2] <- "Soltero"
    ListaVarones[2,1] <- "José"
    ListaVarones[2,2] <- "Soltero"
    ListaVarones[3,1] <- "Luis"
    ListaVarones[3,2] <- "Soltero"

    ListaCasamientos[1,1] <- "Ana"
    ListaCasamientos[1,2] <- "Carlos"
    ListaCasamientos[2,1] <- "María"
    ListaCasamientos[2,2] <- "Luis"

    // Proceso de actualización masiva
    Para i <- 1 Hasta 2 Hacer
        nombreMujer <- ListaCasamientos[i,1]
        nombreVaron <- ListaCasamientos[i,2]

        // Buscar mujer y actualizar
        Para j <- 1 Hasta 3 Hacer
            Si ListaMujeres[j,1] = nombreMujer Entonces
                ListaMujeres[j,2] <- "Casada"
            FinSi
        FinPara

        // Buscar varón y actualizar
        Para j <- 1 Hasta 3 Hacer
            Si ListaVarones[j,1] = nombreVaron Entonces
                ListaVarones[j,2] <- "Casado"
            FinSi
        FinPara
    FinPara

    // Mostrar resultados actualizados
    Escribir "=== Lista de Mujeres Actualizada ==="
    Para j <- 1 Hasta 3 Hacer
        Escribir ListaMujeres[j,1], " - ", ListaMujeres[j,2]
    FinPara

    Escribir ""
    Escribir "=== Lista de Varones Actualizada ==="
    Para j <- 1 Hasta 3 Hacer
        Escribir ListaVarones[j,1], " - ", ListaVarones[j,2]
    FinPara

    Escribir ""
    Escribir "Actualización masiva completada exitosamente."

FinProceso



