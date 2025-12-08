#!/usr/bin/env python
import pytest
import logging

import json


import generic.config as config
from generic.config_logging import init_logging

##########################################################################################################

# ***************************************************************************************
@pytest.fixture(scope="session", autouse=True)
def active_config():
    return config.ActiveConfig(app_name=__name__, config=config.DEV)

@pytest.fixture(scope="session", autouse=True)
def setup_before_any_test(active_config):
    init_logging(active_config)

@pytest.fixture
def mock_tuya_device(mocker) -> 'ThermostatDevice':
    mocker.patch.object(config.ActiveConfig, 'sendPing', return_value=None)

    return object()

@pytest.fixture
def mqtt_service(mock_tuya_device) -> 'MqttClient':
    return object()


# ***************************************************************************************
def test_bridge_get_access_token(mock_tuya_device, mqtt_service):
    # given

    # when

    # then
    assert True


@pytest.mark.skip(reason="Real test")
def test_bridge():
    # given

    # when

    # then
    assert True

@pytest.mark.parametrize('api_response_file_name, plugin_name', [
    ('resources/sample_test_response.json', ''),
])
def test_mapping_json_to_test_data(api_response_file_name, plugin_name):
    # given
    with open(api_response_file_name, 'r') as test_data:
        endpoint_data_content = test_data.read()

    test_data = json.loads(endpoint_data_content)

    # when
    # use data

    # then
    json_text = json.dumps(test_data, indent=4)
    print(json_text)

    assert test_data

# ***************************************************************************************
