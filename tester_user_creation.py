import sender_stand_request
import data

# Crear usuario
response = sender_stand_request.post_new_user(data.user_body)
print("Código de estado:", response.status_code)
print("Respuesta del servidor:", response.json())

# Verificar en la tabla
users_table_response = sender_stand_request.get_users_table()
print("Contenido de la tabla de usuarios:")
print(users_table_response.text)