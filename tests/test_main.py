from fastapi import HTTPException
from fastapi.testclient import TestClient
import pytest
import pytest_mock
from sqlmodel import Session, create_engine

from employee_management.main import Employee, app, get_session


@pytest.fixture
def mock_session(mocker: pytest_mock.MockerFixture):
    return mocker.Mock(spec=Session)

@pytest.fixture
def test_client(mock_session: pytest_mock.MockType):
    def get_mock_session():
        yield mock_session

    app.dependency_overrides[get_session] = get_mock_session
    yield TestClient(app)
    app.dependency_overrides = {}
    

def test_get_employee(test_client: TestClient, mock_session: pytest_mock.MockType):
    mock_session.get.return_value = Employee(name="Ruchita", id=2)
    response = test_client.get("/employee/7")
    body = response.json()
    assert body["id"]==2
    assert body["name"]=="Ruchita"


#Mock for Error testing
def test_error(test_client: TestClient, mock_session: pytest_mock.MockType):
    mock_session.get.return_value = None
    response = test_client.get("/employee/7")
    assert response.json() == {"detail": "Employee not found"}
    assert response.status_code == 404





