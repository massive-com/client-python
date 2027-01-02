from massive import WebSocketClient
from base_ws import BaseTest
from mock_server import subs, port
import asyncio
import json
import unittest
from unittest.mock import patch
from websockets.exceptions import ConnectionClosedError
from websockets.frames import Close
from massive.websocket import EquityTrade


class WebSocketsTest(BaseTest):
    async def test_conn(self):
        c = WebSocketClient(
            api_key="", feed=f"localhost:{port}", verbose=True, secure=False
        )
        self.expectResponse(
            [
                EquityTrade(
                    event_type="T",
                    symbol="AAPL",
                    exchange=10,
                    id="5096",
                    tape=3,
                    price=161.87,
                    size=300,
                    conditions=[14, 41],
                    timestamp=1651684192462,
                    sequence_number=4009402,
                )
            ]
        )
        c.subscribe("T.AAPL")

        def binded(msg):
            self.expectProcessor(msg)

        asyncio.get_event_loop().create_task(c.connect(binded))
        self.expectResponse(
            [
                EquityTrade(
                    event_type="T",
                    symbol="AMZN",
                    exchange=12,
                    id="72815",
                    tape=3,
                    price=161.87,
                    size=1,
                    conditions=[14, 37, 41],
                    timestamp=1651684192536,
                    sequence_number=4009408,
                ),
                EquityTrade(
                    event_type="T",
                    symbol="AMZN",
                    exchange=4,
                    id="799",
                    tape=3,
                    price=161.87,
                    size=100,
                    conditions=None,
                    timestamp=1651684192717,
                    sequence_number=4009434,
                ),
            ]
        )
        c.subscribe("T.AMZN")
        self.assertEqual(subs, c.subs)
        c.unsubscribe_all()
        self.assertEqual(subs, set())
        c.subscribe("T.*")
        self.assertEqual(subs, c.subs)
        c.unsubscribe("T.*")
        self.assertEqual(subs, set())
        await c.close()


class _FakeConnection:
    def __init__(self, script):
        self._script = list(script)
        self.sent = []

    async def recv(self):
        if not self._script:
            raise asyncio.TimeoutError()
        item = self._script.pop(0)
        if isinstance(item, BaseException):
            raise item
        if callable(item):
            item = item()
        if isinstance(item, BaseException):
            raise item
        return item

    async def send(self, data):
        self.sent.append(json.loads(data))

    async def close(self):
        pass


async def _fake_connect(conns):
    for conn in conns:
        yield conn


class WebSocketReconnectTest(unittest.IsolatedAsyncioTestCase):
    async def test_preserves_initial_subs_on_handshake_disconnect(self):
        err = ConnectionClosedError(Close(1006, ""), None)
        first = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                err,
            ]
        )
        second = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                err,
            ]
        )
        c = WebSocketClient(
            api_key="test",
            feed="localhost:0",
            secure=False,
            subscriptions=["T.AAPL"],
            max_reconnects=1,
        )
        with patch(
            "massive.websocket.connect",
            side_effect=lambda *a, **kw: _fake_connect([first, second]),
        ):
            with self.assertRaises(ConnectionClosedError):
                await c.connect(lambda msgs: asyncio.sleep(0))

        self.assertEqual(
            second.sent,
            [
                {"action": "auth", "params": "test"},
                {"action": "subscribe", "params": "T.AAPL"},
            ],
        )
        self.assertEqual(c.subs, set())
        self.assertEqual(c.scheduled_subs, {"T.AAPL"})
        self.assertTrue(c.schedule_resub)

    async def test_preserves_pending_subscribe_on_disconnect(self):
        err = ConnectionClosedError(Close(1006, ""), None)
        c = WebSocketClient(
            api_key="test",
            feed="localhost:0",
            secure=False,
            subscriptions=["T.AAPL"],
            max_reconnects=1,
        )

        def queue_pending():
            c.subscribe("T.MSFT")
            return err

        first = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                queue_pending,
            ]
        )
        second = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                err,
            ]
        )
        with patch(
            "massive.websocket.connect",
            side_effect=lambda *a, **kw: _fake_connect([first, second]),
        ):
            with self.assertRaises(ConnectionClosedError):
                await c.connect(lambda msgs: asyncio.sleep(0))

        sub_msgs = [m for m in second.sent if m["action"] == "subscribe"]
        self.assertEqual(len(sub_msgs), 1)
        self.assertEqual(set(sub_msgs[0]["params"].split(",")), {"T.AAPL", "T.MSFT"})

    async def test_preserves_pending_unsubscribe_on_disconnect(self):
        err = ConnectionClosedError(Close(1006, ""), None)
        c = WebSocketClient(
            api_key="test",
            feed="localhost:0",
            secure=False,
            subscriptions=["T.AAPL"],
            max_reconnects=1,
        )

        def queue_unsub():
            c.unsubscribe("T.AAPL")
            return err

        first = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                queue_unsub,
            ]
        )
        second = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                err,
            ]
        )
        with patch(
            "massive.websocket.connect",
            side_effect=lambda *a, **kw: _fake_connect([first, second]),
        ):
            with self.assertRaises(ConnectionClosedError):
                await c.connect(lambda msgs: asyncio.sleep(0))

        sub_msgs = [m for m in second.sent if m["action"] == "subscribe"]
        self.assertEqual(sub_msgs, [])
        self.assertEqual(c.subs, set())
        self.assertEqual(c.scheduled_subs, set())

    async def test_steady_state_disconnect_resubscribes_active_subs(self):
        err = ConnectionClosedError(Close(1006, ""), None)
        first = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                err,
            ]
        )
        second = _FakeConnection(
            [
                json.dumps([{"ev": "status", "status": "connected"}]),
                json.dumps([{"ev": "status", "status": "auth_success"}]),
                err,
            ]
        )
        c = WebSocketClient(
            api_key="test",
            feed="localhost:0",
            secure=False,
            subscriptions=["T.AAPL"],
            max_reconnects=1,
        )
        with patch(
            "massive.websocket.connect",
            side_effect=lambda *a, **kw: _fake_connect([first, second]),
        ):
            with self.assertRaises(ConnectionClosedError):
                await c.connect(lambda msgs: asyncio.sleep(0))

        sub_msgs = [m for m in second.sent if m["action"] == "subscribe"]
        self.assertEqual(sub_msgs, [{"action": "subscribe", "params": "T.AAPL"}])
