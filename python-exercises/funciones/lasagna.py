"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""

EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2 #Tiempo en minuto por capas 

def bake_time_remaining(elapsed_bake_time):
    """ Calcular el tiempo de horneado restante.

    :param elapsed_bake_time: int - tiempo de horneado que ya pasó. 
    :return: int - tiempo (en minutos) que queda de horneado derivando de EXPECTED_BAKE_TIME

    La función toma el tiempo que la lasaña ha estado en el horno como un argumento y regresa 
    cuántos minutos la lasaña todavía necesita hornearse basandose en EXPECTED_BAKE_TIME
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """ Calcular el tiempo de preparación.

    :param number_of_layers: int - el número de capas que tiene la lasaña
    :return: int - tiempo total (en minutos) de preparación para las capas dadas

    La función toma el número de capas añadidas a la lasaña como argumento y regresa cuántos minutos
    de preparación necesita, basado en PREPARATION_TIME.

    """
    return number_of_layers * PREPARATION_TIME 

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """ Calcula el tiempo total transcurrido (preparación + horneado)

    :param number_of_layers: int - número de capas agregadas a la lasaña
    :param elapsed_bake_time: int - tiempo que lleva de horneado
    :return: int - tiempo total transcurrido (en minutos) en horneado y preparación 

    La función toma el número de capas en la lasaña y el tiempo que lleva de horneado 
    como argumentos y devuelve el total de tiempo (en minutos) que lleva el tiempo de 
    preparación y el tiempo de horneado.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time

