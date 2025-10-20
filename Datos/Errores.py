class ErrorControlAlumnos(Exception):
    pass
if __name__ == '__main__':
    print('\n Control de errores'.ljust(40, '-'))
    try:
        #division = 8/0
        raise ErrorControlAlumnos('Telefono invalido ')
    
        print('---El bloque try---')
    except Exception as e:
        print(f'{type(e).__name__} : {e}')
    finally:
        print('**** Siempre me ejecuto ****')
    print('Fin del programa.... ')
    print()


