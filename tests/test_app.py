# tests/test_app.py
import streamlit.testing as st_test

def test_app_runs():
    app = st_test.AppTest.from_file("frontend/app.py").run()
    assert app.session_state is not None