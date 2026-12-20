from __future__ import annotations

import asyncio
import base64
from io import BytesIO
import os
from PIL import Image
from csp_mcp.errors import BridgeError
import re
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from mcp.types import ImageContent, TextContent

from csp_mcp import app


class AppContractTests(unittest.IsolatedAsyncioTestCase):
    async def test_registered_tools_match_the_documented_tool_contract(self) -> None:
        registered = {tool.name for tool in await app.mcp.list_tools()}
        catalog = (Path(__file__).resolve().parent.parent / "docs" / "TOOL_CATALOG.md").read_text(
            encoding="utf-8"
        )
        documented = set(re.findall(r"\| `(csp_[^`]+)` \|", catalog))
        self.assertEqual(len(registered), 48)
        self.assertEqual(registered, documented)

        preflight = app.mcp._tool_manager.get_tool("csp_preflight")
        self.assertTrue(preflight.annotations.destructiveHint)
        self.assertTrue(preflight.annotations.openWorldHint)

    async def test_stroke_preview_is_read_only_and_transparent(self) -> None:
        payload = {
            "width": 96, "height": 64, "brush_px": 10,
            "strokes": [{"points": [{"x": .2, "y": .5, "pressure": .1},
                                    {"x": .8, "y": .5, "pressure": 1}]}],
        }
        with patch.object(app.controller, "_target", side_effect=AssertionError("CSP was accessed")):
            result = await app.mcp.call_tool("csp_preview_strokes", payload)
        image = Image.open(BytesIO(base64.b64decode(result[1].data)))
        self.assertEqual(image.size, (96, 64))
        self.assertEqual(image.mode, "RGBA")
        self.assertEqual(image.getpixel((0, 0))[3], 0)
        self.assertGreater(image.getpixel((48, 32))[3], 200)
        self.assertGreater(image.getpixel((70, 35))[3], image.getpixel((24, 35))[3])
        self.assertTrue(app.mcp._tool_manager.get_tool("csp_preview_strokes").annotations.readOnlyHint)
        payload["strokes"][0]["points"][0]["x"] = 2
        with self.assertRaises(Exception):
            await app.mcp.call_tool("csp_preview_strokes", payload)

    async def test_experimental_helpers_are_blocked_before_accessing_csp(self) -> None:
        with patch.dict(os.environ, {"CSP_MCP_ENABLE_EXPERIMENTAL_INPUT": "0"}):
            with patch.object(app.controller, "_target") as target:
                for operation in (
                    lambda: app.controller.quick_draw([]),
                    lambda: app.controller.quick_shortcut(["CTRL", "Z"]),
                    app.controller.new_layer,
                    app.controller.draw_head,
                ):
                    with self.assertRaises(BridgeError) as exc:
                        operation()
                    self.assertEqual(exc.exception.code, "E_POLICY_DENIED")
                target.assert_not_called()

    async def test_capture_returns_native_content_without_structured_base64_duplicate(self) -> None:
        with patch.object(
            app.controller,
            "capture",
            return_value=({"captureId": "fixture", "authorizableForInput": False}, b"png-fixture"),
        ):
            result = await app.mcp.call_tool("csp_capture", {})

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 2)
        self.assertIsInstance(result[0], TextContent)
        self.assertIsInstance(result[1], ImageContent)
        self.assertNotIn("cG5nLWZpeHR1cmU=", result[0].text)
        tool = app.mcp._tool_manager.get_tool("csp_capture")
        self.assertIsNone(tool.fn_metadata.output_schema)
        self.assertFalse(tool.fn_metadata.wrap_output)

    async def test_blocking_controller_call_does_not_block_mcp_event_loop(self) -> None:
        started = threading.Event()

        def slow_call():
            started.set()
            time.sleep(0.35)
            return "slow"

        slow_task = asyncio.create_task(app._call(slow_call))
        self.assertTrue(await asyncio.to_thread(started.wait, 1.0))
        began = time.perf_counter()
        self.assertEqual(await app._call(lambda: "fast"), "fast")
        self.assertLess(time.perf_counter() - began, 0.2)
        self.assertEqual(await slow_task, "slow")

    async def test_cancelled_wrapper_waits_for_cooperative_worker_cleanup(self) -> None:
        started = threading.Event()
        stopped = threading.Event()

        def cancellable_call():
            started.set()
            while True:
                event = app.controller._current_cancel_event()
                if event is not None and event.is_set():
                    stopped.set()
                    return "stopped"
                time.sleep(0.01)

        task = asyncio.create_task(app._call(cancellable_call))
        self.assertTrue(await asyncio.to_thread(started.wait, 1.0))
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertTrue(stopped.is_set())

    async def test_repeated_cancellation_still_joins_cooperative_worker(self) -> None:
        started = threading.Event()
        saw_cancel = threading.Event()
        release = threading.Event()
        stopped = threading.Event()

        def cancellable_call():
            started.set()
            while True:
                event = app.controller._current_cancel_event()
                if event is not None and event.is_set():
                    saw_cancel.set()
                    release.wait(1.0)
                    stopped.set()
                    return "stopped"
                time.sleep(0.005)

        task = asyncio.create_task(app._call(cancellable_call))
        self.assertTrue(await asyncio.to_thread(started.wait, 1.0))
        task.cancel()
        self.assertTrue(await asyncio.to_thread(saw_cancel.wait, 1.0))
        task.cancel()
        await asyncio.sleep(0)
        self.assertFalse(task.done())
        release.set()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertTrue(stopped.is_set())


if __name__ == "__main__":
    unittest.main()
