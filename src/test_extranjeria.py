from extranjeria import*

#funciones de testeo
#---------------------------------------------------------------------------------------

def test_lee_datos_extranjerias():
    lista_aux=lee_datos_extranjeria("data/extranjeriaSevilla.csv")
    print ("registros leidos " ,len(lista_aux))
    print("Mostrando los tres primeros: " , lista_aux[:3])


def test_numero_nacionalidades_distintas():
    lista_aux=lee_datos_extranjeria("data/extranjeriaSevilla.csv")
    print(f"Hay {numero_nacionalidades_distintas(lista_aux)} nacionalidades distintas")


def test_secciones_distritos_con_nacionalidades():
    lista_aux=lee_datos_extranjeria("data/extranjeriaSevilla.csv")
    res=secciones_distritos_con_nacionalidades(lista_aux,('ITALIA', 'ALEMANIA'))
    print(res[:3])

def test_total_extranjeros_por_pais():
    lista_aux=lee_datos_extranjeria("data/extranjeriaSevilla.csv")
    print ("Mostrando el número de residentes para algunos países de procedencia:")
    print(total_extranjeros_por_pais(lista_aux))


def test_top_n_extranjeria():
    lista_aux=lee_datos_extranjeria("data/extranjeriaSevilla.csv")
    print(top_n_extranjeria(lista_aux,5))









#main
#----------------------------------------------------------------------------------------
if __name__ == "__main__":
    #test_lee_datos_extranjerias()
    #test_numero_nacionalidades_distintas()
    #test_secciones_distritos_con_nacionalidades()
    # test_total_extranjeros_por_pais()
    test_top_n_extranjeria()