import sender_stand_request
import data

def get_user_body(first_name):
    current_body = data.user_body.copy()
    current_body["firstName"] = first_name
    return current_body

def positive_assert (first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""
    users_table_response = sender_stand_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
               + user_body["address"] + ",,," + user_response.json()["authToken"]
    assert users_table_response.text.count (str_user) == 1

def test_create_user_2_letter_in_first_name_get_success_response():
    positive_assert('Aa')

def test_create_user_15_letter_in_first_name_get_success_response():
    positive_assert('Aaaaaaaaaaaaaaa')

def negative_assert (first_name):
    user_body = get_user_body(first_name)
    response =sender_stand_request.post_new_user(user_body)
    print(user_body)
    print(response.status_code)
    print(response.json())
    assert response.status_code == 400
    assert response.json ()['code']
    assert response.json()['message'] == "Has introducido un nombre de usuario no válido. " \
                                         "El nombre solo puede contener letras del alfabeto latino, " \
                                         "la longitud debe ser de 2 a 15 caracteres."
def test_create_user_symbol_in_first_name_get_failure_response():
    negative_assert ('%&/$')

def test_create_user_1_letter_in_first_name_get_error_response():
    negative_assert ('A')

def test_create_user_16_letter_in_first_name_get_error_response():
    negative_assert ('Aaaaaaaaaaaaaaaa')
def test_create_user_has_space_in_first_name_get_error_response():
    negative_assert ('Luis Fernando')
def test_create_user_has_special_symbol_in_first_name_get_error_response():
    negative_assert ("\"№%@\",")
def test_create_user_has_number_in_first_name_get_error_response():
    negative_assert ("0sv4ldo")


def negative_assert_no_first_name (user_body):
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 400
    assert user_response.json()["code"]
    assert user_response.json()["message"] == "No se han aprobado todos los parámetros requeridos"

def test_create_user_no_first_name_get_error_response():
    user_body = data.user_body.copy()
    user_body.pop ("firstName")
    negative_assert_no_first_name (user_body)

def negative_assert_empty_first_name_get_error_response ():
    user_body = get_user_body ("")
    negative_assert_no_first_name (user_body)

def test_create_user_number_type_first_name_get_error_response ():
    user_body = get_user_body (12)
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 400


