import pytest
import requests
from ..src.preflights.check_okx import check_okx
from ..src.preflights.check_result import CheckResult

class TestCheckOkx:

    def test_returns_ready_when_api_returns_code_0(self, mocker):
        mock_resp = mocker.Mock()
        mock_resp.json.return_value = {
            "code": "0",
            "data": []
        }
        mocker.patch("requests.get", return_value=mock_resp)
        result = check_okx()
        assert isinstance(result, CheckResult)
        assert result.name == "OKX api"
        assert result.status == "ready"
        assert result.message == "reachable"

    def test_returns_error_on_network_failure(self, mocker):
        mocker.patch("requests.get", side_effect=requests.ConnectionError("timeout"))
        result = check_okx()
        assert result.status == "error"

    @pytest.mark.slow
    def test_real(self):
        result = check_okx()
        assert result.status in ("ready", "error"), (
            f"Unexpected status: {result.status} – {result.message}"
        )