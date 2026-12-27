"""Runtime-only smoke tests; run separately from the lightweight pytest suite."""

import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch


class RuntimeSmokeTests(unittest.TestCase):
    def setUp(self):
        self.home = Path(self.enterContext(TemporaryDirectory()))
        self.enterContext(patch.dict(os.environ, {
            "HF_HOME": str(self.home),
            "HF_HUB_CACHE": str(self.home / "hub"),
            "HF_TOKEN_PATH": str(self.home / "token"),
            "HF_HUB_OFFLINE": "1",
            "HF_HUB_DISABLE_IMPLICIT_TOKEN": "1",
            "HF_TOKEN": "",
            "HUGGING_FACE_HUB_TOKEN": "",
        }))
        for method in ("connect", "connect_ex"):
            blocked = self.enterContext(patch(
                f"socket.socket.{method}",
                side_effect=AssertionError("Smoke tests must not access the network"),
            ))
            self.addCleanup(blocked.assert_not_called)

    def test_runtime_imports(self):
        from pocket_tts import TTSModel, import_model_state, export_model_state
        from huggingface_hub import login, logout
        from tokenizers import Tokenizer
        from tokenizers.models import WordLevel
        import soundfile

        for api in (TTSModel.load_model, TTSModel.get_state_for_audio_prompt,
                    TTSModel.generate_audio, import_model_state,
                    export_model_state, login, logout):
            self.assertTrue(callable(api))

        tokenizer = Tokenizer(WordLevel({"[UNK]": 0, "hello": 1}, unk_token="[UNK]"))
        self.assertEqual(tokenizer.encode("hello").ids, [1])
        self.assertIn("WAV", soundfile.available_formats())

    def test_health_without_model(self):
        from fastapi.testclient import TestClient

        # The server imports these modules by their top-level names.
        engine_dir = Path(__file__).resolve().parents[1] / "engine"
        self.enterContext(patch.object(sys, "path", [str(engine_dir), *sys.path]))
        import tts_engine
        import voice_registry

        self.enterContext(patch.multiple(
            voice_registry,
            DATA_DIR=self.home / "data",
            CONFIG_FILE=self.home / "data" / "config.json",
            CLONED_DIR=self.home / "data" / "cloned",
        ))
        with patch.object(tts_engine.TTSEngine, "load_model",
                          side_effect=AssertionError("Model loading is forbidden")) as load:
            from engine import server

            with TestClient(server.app) as client:
                response = client.get("/api/health")

            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), {
                "status": "healthy",
                "server": "running",
                "model_loaded": False,
                "total_voices": len(voice_registry.BUILTIN_VOICES),
                "version": server.app.version,
            })
            load.assert_not_called()
