"""Tests for yt_upload.py against a stand-in YouTube on this machine. Run: python3 tools/test_yt_upload.py"""
import base64, hashlib, contextlib, datetime as dt, http.server, io, json, os, re, subprocess, sys, tempfile, threading, unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_upload as up


class FakeYouTube(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def answer(self, status, data=None, **headers):
        raw = json.dumps(data).encode() if data is not None else b""
        self.send_response(status)
        for k, v in headers.items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def body(self):
        return self.rfile.read(int(self.headers.get("Content-Length", 0)))

    def do_GET(self):
        if "/videos?" in self.path:
            live = json.loads(json.dumps(self.server.meta))
            live["status"].pop("containsSyntheticMedia")  # as the real one: never listed afterwards
            live["status"].update(self.server.changed)
            return self.answer(200, {"items": [live]})
        self.answer(200, {"items": [{"snippet": {"title": "Test", "customUrl": self.server.handle_name}}]})

    def do_POST(self):
        raw, s = self.body(), self.server
        if self.path == "/token":
            return self.answer(200, {"access_token": "t", "expires_in": 3600})
        if "thumbnails" in self.path:
            s.thumb = raw
            return self.answer(200, {})
        s.meta = json.loads(raw)
        self.answer(200, Location=f"http://127.0.0.1:{s.server_port}/session")

    def do_PUT(self):
        raw, s = self.body(), self.server
        s.puts += 1
        if s.puts == 2:  # half the second piece arrives, then the server fails
            s.data += raw[: len(raw) // 2]
            return self.answer(503)
        rng = self.headers["Content-Range"]
        size = int(rng.split("/")[1])
        if not rng.startswith("bytes */"):
            assert int(re.match(r"bytes (\d+)-", rng).group(1)) == len(s.data), "sent the wrong piece"
            s.data += raw
        if len(s.data) == size:
            return self.answer(200, {"id": "abc123", **s.meta})
        self.answer(308, Range=f"bytes=0-{len(s.data) - 1}")


class Upload(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = self.tmp.name
        self.folder = os.path.join(root, "projects", "demo")
        os.makedirs(self.folder)
        open(os.path.join(root, "STATUS.md"), "w").write('handle: "@DemoChannel"\n')
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "testsrc=s=320x180:d=3", "-b:v", "3M",
                        os.path.join(root, "v.mp4")], check=True)
        open(os.path.join(root, "t.jpg"), "wb").write(b"jpegbytes")
        self.plan = {"items": {"main": {"file": "v.mp4", "title": "A title", "description": "Words", "category": "Education",
                                        "synthetic": False, "thumbnail": "t.jpg",
                                        "approved": {"on": "2027-01-02", "words": "yes, final", "sha256": self.sha(root)}}}}
        self.save()
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), FakeYouTube)
        self.srv.handle_name, self.srv.data, self.srv.puts, self.srv.meta, self.srv.thumb = "@demochannel", b"", 0, None, None
        self.srv.changed = {}
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.addCleanup(self.srv.server_close)
        self.addCleanup(self.srv.shutdown)
        base = f"http://127.0.0.1:{self.srv.server_port}"
        key = base64.urlsafe_b64encode(json.dumps({"client_id": "a", "client_secret": "b", "refresh_token": "c"}).encode()).decode().rstrip("=")
        for p in (mock.patch.multiple(up, ROOT=root, SHARED=root, API=base, TOKEN_URL=base + "/token", CHUNK=16384),
                  mock.patch.object(up.time, "sleep"),
                  mock.patch.dict(os.environ, {"YOUTUBE_KEY_DEMOCHANNEL": key, "no_proxy": "127.0.0.1"})):
            p.start()
            self.addCleanup(p.stop)

    def sha(self, root):
        return hashlib.sha256(open(os.path.join(root, "v.mp4"), "rb").read()).hexdigest()

    def save(self):
        json.dump(self.plan, open(os.path.join(self.folder, "upload.json"), "w"))

    def run_tool(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = up.main(["demo", *args])
        return code, out.getvalue()

    def test_check_uploads_nothing(self):
        code, out = self.run_tool()
        self.assertEqual(code, 0)
        self.assertIn("Connected to YouTube as Test", out)
        self.assertIsNone(self.srv.meta)

    def test_scheduled_upload_survives_a_dropped_connection_and_never_repeats(self):
        when = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=2)).isoformat()
        code, out = self.run_tool("--item", "main", "--go", "--publish-at", when)
        self.assertEqual(code, 0, out)
        self.assertIn("all as asked", out)
        self.assertEqual(self.srv.data, open(os.path.join(self.tmp.name, "v.mp4"), "rb").read())
        self.assertEqual(self.srv.meta["status"]["privacyStatus"], "private")
        self.assertTrue(self.srv.meta["status"]["publishAt"].endswith("Z"))
        self.assertEqual(self.srv.thumb, b"jpegbytes")
        self.assertEqual(json.load(open(os.path.join(self.folder, "uploaded.json")))["main"]["id"], "abc123")
        with self.assertRaisesRegex(up.Stop, "Already uploaded"):
            self.run_tool("--item", "main", "--go", "--private")

    def test_says_when_youtube_changed_a_setting(self):
        self.srv.changed = {"selfDeclaredMadeForKids": True, "publishAt": None}
        when = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=2)).isoformat()
        code, out = self.run_tool("--item", "main", "--go", "--publish-at", when)
        self.assertEqual(code, 1)
        self.assertIn("selfDeclaredMadeForKids: asked for 'False', YouTube has 'True'", out)
        self.assertIn("publishAt: asked for", out)
        self.assertTrue(os.path.exists(os.path.join(self.folder, "uploaded.json")))

    def test_refuses_the_wrong_channel(self):
        self.srv.handle_name = "@someoneelse"
        with self.assertRaisesRegex(up.Stop, "not @DemoChannel"):
            self.run_tool("--item", "main", "--go", "--private")
        self.assertIsNone(self.srv.meta)

    def test_refuses_unclear_or_past_times(self):
        for args, words in ((["--private", "--publish-at", "2030-01-01T10:00+00:00"], "one of them"), ([], "one of them"),
                            (["--publish-at", "2030-01-01T10:00"], "time zone"), (["--publish-at", "2020-01-01T10:00+00:00"], "30 minutes")):
            with self.assertRaisesRegex(up.Stop, words):
                self.run_tool("--item", "main", "--go", *args)
        self.assertIsNone(self.srv.meta)

    def test_needs_the_owners_yes_to_this_exact_file(self):
        for approved, words in ((None, "hasn't approved"), ({"on": "2027-01-02", "words": "yes", "sha256": "0" * 64}, "has changed")):
            self.plan["items"]["main"]["approved"] = approved
            self.save()
            with self.assertRaisesRegex(up.Stop, words):
                self.run_tool("--item", "main", "--go", "--private")
        self.assertIsNone(self.srv.meta)

    def test_problems_stop_the_upload(self):
        self.plan["items"]["main"].update(title="x" * 101, description="a < b")
        self.save()
        code, out = self.run_tool()
        self.assertEqual(code, 1)
        self.assertIn("100 characters", out)
        self.assertIn("< and >", out)
        with self.assertRaisesRegex(up.Stop, "problems above"):
            self.run_tool("--item", "main", "--go", "--private")


if __name__ == "__main__":
    unittest.main(warnings="ignore")
