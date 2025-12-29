"""
Script de pruebas automáticas para la API
Ejecutar: python test_api.py
"""
import requests
import json
from typing import Optional

BASE_URL = "http://localhost:8000/api/v1"
token: Optional[str] = None


def print_response(title: str, response: requests.Response):
    """Pretty print de respuestas"""
    print(f"\n{'='*60}")
    print(f"🔍 {title}")
    print(f"{'='*60}")
    print(f"Status: {response.status_code}")
    try:
        print(f"Response: {json.dumps(response.json(), indent=2)}")
    except:
        print(f"Response: {response.text}")


def test_health_check():
    """Test 1: Health check"""
    response = requests.get("http://localhost:8000/health")
    print_response("Test 1: Health Check", response)
    assert response.status_code == 200, "Health check failed"
    print("✅ Health check passed")


def test_login_success():
    """Test 2: Login exitoso"""
    global token
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@example.com", "password": "admin123"}
    )
    print_response("Test 2: Login Success", response)
    assert response.status_code == 200, "Login failed"
    token = response.json()["access_token"]
    assert token is not None, "Token not received"
    print("✅ Login successful")


def test_login_failure():
    """Test 3: Login con credenciales incorrectas"""
    response = requests.post(
        f"{BASE_URL}/auth/login",
        json={"email": "admin@example.com", "password": "wrong"}
    )
    print_response("Test 3: Login Failure", response)
    assert response.status_code == 401, "Should fail with 401"
    print("✅ Login failure handled correctly")


def test_create_task():
    """Test 4: Crear tarea"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(
        f"{BASE_URL}/tasks/",
        headers=headers,
        json={
            "title": "Tarea de prueba automática",
            "description": "Esta tarea fue creada por el script de pruebas",
            "status": "pending"
        }
    )
    print_response("Test 4: Create Task", response)
    assert response.status_code == 201, "Task creation failed"
    assert "id" in response.json(), "Task ID not returned"
    print("✅ Task created successfully")
    return response.json()["id"]


def test_create_task_without_auth():
    """Test 5: Crear tarea sin autenticación"""
    response = requests.post(
        f"{BASE_URL}/tasks/",
        json={"title": "Test", "status": "pending"}
    )
    print_response("Test 5: Create Task Without Auth", response)
    assert response.status_code == 403, "Should fail with 403"
    print("✅ Authentication required works")


def test_list_tasks():
    """Test 6: Listar tareas con paginación"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        f"{BASE_URL}/tasks/?page=1&page_size=5",
        headers=headers
    )
    print_response("Test 6: List Tasks", response)
    assert response.status_code == 200, "List tasks failed"
    data = response.json()
    assert "items" in data, "Items not in response"
    assert "total" in data, "Total not in response"
    assert "page" in data, "Page not in response"
    assert "page_size" in data, "Page size not in response"
    print("✅ Task listing works")


def test_filter_by_status():
    """Test 7: Filtrar tareas por status"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        f"{BASE_URL}/tasks/?status=pending",
        headers=headers
    )
    print_response("Test 7: Filter by Status", response)
    assert response.status_code == 200, "Filter failed"
    data = response.json()
    if data["items"]:
        for item in data["items"]:
            assert item["status"] == "pending", "Filter not working"
    print("✅ Status filter works")


def test_get_task(task_id: int):
    """Test 8: Obtener una tarea específica"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        f"{BASE_URL}/tasks/{task_id}",
        headers=headers
    )
    print_response(f"Test 8: Get Task {task_id}", response)
    assert response.status_code == 200, "Get task failed"
    assert response.json()["id"] == task_id, "Wrong task returned"
    print("✅ Get task works")


def test_update_task(task_id: int):
    """Test 9: Actualizar una tarea"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.put(
        f"{BASE_URL}/tasks/{task_id}",
        headers=headers,
        json={"status": "in_progress"}
    )
    print_response(f"Test 9: Update Task {task_id}", response)
    assert response.status_code == 200, "Update task failed"
    assert response.json()["status"] == "in_progress", "Status not updated"
    print("✅ Task update works")


def test_delete_task(task_id: int):
    """Test 10: Eliminar una tarea"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.delete(
        f"{BASE_URL}/tasks/{task_id}",
        headers=headers
    )
    print_response(f"Test 10: Delete Task {task_id}", response)
    assert response.status_code == 204, "Delete task failed"
    print("✅ Task deletion works")


def test_get_deleted_task(task_id: int):
    """Test 11: Intentar obtener tarea eliminada"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(
        f"{BASE_URL}/tasks/{task_id}",
        headers=headers
    )
    print_response(f"Test 11: Get Deleted Task {task_id}", response)
    assert response.status_code == 404, "Should return 404"
    print("✅ 404 for deleted task works")


def test_invalid_status():
    """Test 12: Crear tarea con status inválido"""
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(
        f"{BASE_URL}/tasks/",
        headers=headers,
        json={
            "title": "Test",
            "status": "invalid_status"
        }
    )
    print_response("Test 12: Invalid Status", response)
    assert response.status_code == 422, "Should fail with 422"
    print("✅ Validation works")


def main():
    """Ejecutar todas las pruebas"""
    print("\n" + "="*60)
    print("🚀 INICIANDO PRUEBAS AUTOMÁTICAS DE LA API")
    print("="*60)
    
    try:
        # Tests básicos
        test_health_check()
        test_login_success()
        test_login_failure()
        
        # Tests de CRUD
        task_id = test_create_task()
        test_create_task_without_auth()
        test_list_tasks()
        test_filter_by_status()
        test_get_task(task_id)
        test_update_task(task_id)
        
        # Tests de validación
        test_invalid_status()
        
        # Test de eliminación (al final para no afectar otros tests)
        test_delete_task(task_id)
        test_get_deleted_task(task_id)
        
        print("\n" + "="*60)
        print("✅ TODAS LAS PRUEBAS PASARON EXITOSAMENTE")
        print("="*60)
        
    except AssertionError as e:
        print("\n" + "="*60)
        print(f"❌ PRUEBA FALLIDA: {e}")
        print("="*60)
        return False
    except requests.exceptions.ConnectionError:
        print("\n" + "="*60)
        print("❌ ERROR: No se pudo conectar a la API")
        print("Asegúrate de que el servidor esté corriendo en http://localhost:8000")
        print("="*60)
        return False
    except Exception as e:
        print("\n" + "="*60)
        print(f"❌ ERROR INESPERADO: {e}")
        print("="*60)
        return False
    
    return True


if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)