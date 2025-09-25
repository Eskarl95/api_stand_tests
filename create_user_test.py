import sender_stand_request
import data
from data import get_user_body
# Prueba 3. Creación de un nuevo usuario o usuaria
# Utiliza la función negative_assert_symbol() que recibe la variable first_name como entrada y ayuda a construir la prueba completa.

def negative_assert_symbol(first_name):
    # La versión actualizada del cuerpo de solicitud con el nombre "Aa" se guarda en la variable "user_body"
    user_body = get_user_body(first_name)
   # Comprueba si la variable response almacena el resultado de la solicitud
    user_response = sender_stand_request.post_new_user(user_body)

    # Comprueba si el código de estado es 400
    assert user_response.status_code == 400
    # Comprueba si el atributo "code" en el cuerpo de respuesta es 400
    assert user_response.json()["code"] == 400
    # Comprueba si el atributo "message" en el cuerpo de la respuesta se ve así
    assert user_response.json()["message"] == "Has introducido un nombre de usuario no válido. " \
                                         "El nombre solo puede contener letras del alfabeto latino, "\
                                         "la longitud debe ser de 2 a 15 caracteres."

def test_create_user_1_letter_in_first_name_get_error_response():
    negative_assert_symbol("A")