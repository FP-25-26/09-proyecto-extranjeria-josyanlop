#imports
#-------------------------------------------------------------------------------------------------------------
from typing  import NamedTuple , Dict
import csv 


#funciones
#-----------------------------------------------------------------------------------------------------------
RegistroExtranjeria = NamedTuple("RegistroExtranjeria", [("distrito",str),("seccion", str),("barrio", str),
                    ("pais",str),("hombres", int),("mujeres", int)])


def lee_datos_extranjeria(fichero:str)->list[RegistroExtranjeria]:
    res=[]
    with open (fichero , 'r' , encoding='utf-8')as f:
        lector =csv.reader(f)
        next(lector)
        for e in lector:
            distrito=e[0]
            seccion=e[1]
            barrio= e[2]
            pais =e[3]
            hombres=int(e[4])
            mujeres=int(e[5])
            tupla=RegistroExtranjeria(distrito,seccion,barrio,pais,hombres,mujeres)
            res.append(tupla)
    return res 



#----------------------------------------------------------------------------------------------------------------

def numero_nacionalidades_distintas(registros:list[RegistroExtranjeria])->int:

    return len({r.pais for r in registros})



#---------------------------------------------------------------------------------------------------------------------

def secciones_distritos_con_nacionalidades(registros:list[RegistroExtranjeria], paises:set[str])->list[tuple]:
    res=[]
    for registro in registros:
        if registro.pais in paises:
            res.append((registro.distrito,registro.seccion))
    return res

#POR COMPRESION
# def secciones_distritos_con_nacionalidades(registros: list[RegistroExtranjeria],paises: set[str]) -> list[tuple]:
#     return [(registro.seccion, registro.distrito)for registro in registros if registro.pais in paises]


#------------------------------------------------------------------------------------------------------------------------


def total_extranjeros_por_pais(registros:list[RegistroExtranjeria])->Dict[str,int]:
    res=dict()
    for registro in registros:
        if registro.pais in res:
            res[registro.pais]+= (registro.hombres + registro.mujeres)
        else:
            res[registro.pais] = (registro.hombres + registro.mujeres)
    return res

#---------------------------------------------------------------------------------------------

def top_n_extranjeria(registros:list[RegistroExtranjeria],  n:int=3)->list[tuple]:
    registros_ordenados=sorted(registros, key=lambda r:(r.hombres + r.mujeres) , reverse=True)
    res=registros_ordenados[:n]
    return [(r.pais ,(r.hombres + r.mujeres)) for r in res]


















