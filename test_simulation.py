import unittest
from claudefastf1_app import app, DRIVERS


class SimulationTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_invalid_inputs(self):
        driver = next(iter(DRIVERS))
        for body in ([], {"simulations": 0}, {"simulations": 5001},
                     {"simulations": True}, {"laps": -1}, {"laps": 1.5},
                     {"drivers": [driver, driver]}, {"drivers": ["unknown"]}):
            with self.subTest(body=body):
                self.assertEqual(self.client.post("/api/simulate", json=body).status_code, 400)

    def test_short_race(self):
        body = {"simulations": 2, "laps": 5}
        response = self.client.post("/api/simulate", json=body)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["simulations"], 2)
        self.assertTrue(response.json["drivers"])
