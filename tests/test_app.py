"""Security and data-provenance tests for Workforce Gap Analyzer."""

from __future__ import annotations

import io
import unittest
from zipfile import ZIP_DEFLATED, ZipFile

from app import (
    MAX_DOCX_UNCOMPRESSED_BYTES,
    MAX_RESUME_BYTES,
    app,
)


class WorkforceAppTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def upload(self, filename: str, content: bytes, city: str = "bangalore"):
        return self.client.post(
            "/api/upload-resume",
            data={
                "city": city,
                "resume": (io.BytesIO(content), filename),
            },
            content_type="multipart/form-data",
        )

    def test_job_api_marks_bundled_records_as_demo_data(self):
        response = self.client.get("/api/jobs/bangalore")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertEqual(data["data_status"], "illustrative_demo")
        self.assertIn("not live market observations", data["data_notice"])
        self.assertTrue(data["jobs"])

    def test_valid_utf8_text_resume_returns_demo_recommendations(self):
        response = self.upload(
            "resume.txt",
            b"Python developer with AWS, SQL, Docker and 3 years experience",
        )
        self.assertEqual(response.status_code, 200)
        result = response.get_json()
        self.assertEqual(result["data_status"], "illustrative_demo")
        self.assertTrue(result["recommendations"])

    def test_unsupported_extension_is_rejected(self):
        response = self.upload("resume.exe", b"not a resume")
        self.assertEqual(response.status_code, 400)
        self.assertIn("Unsupported file type", response.get_json()["error"])

    def test_empty_resume_is_rejected(self):
        response = self.upload("resume.txt", b"")
        self.assertEqual(response.status_code, 400)
        self.assertIn("empty", response.get_json()["error"].lower())

    def test_resume_larger_than_five_megabytes_is_rejected(self):
        response = self.upload(
            "large.txt",
            b"A" * (MAX_RESUME_BYTES + 1),
        )
        self.assertEqual(response.status_code, 413)

    def test_pdf_extension_requires_pdf_signature(self):
        response = self.upload("resume.pdf", b"not really a PDF")
        self.assertEqual(response.status_code, 400)
        self.assertIn("valid PDF", response.get_json()["error"])

    def test_docx_must_be_a_valid_zip_document(self):
        response = self.upload("resume.docx", b"not a zip archive")
        self.assertEqual(response.status_code, 400)
        self.assertIn("valid DOCX", response.get_json()["error"])

    def test_docx_expansion_limit_blocks_compressed_archive_bomb(self):
        archive = io.BytesIO()
        with ZipFile(archive, "w", compression=ZIP_DEFLATED) as document:
            document.writestr("[Content_Types].xml", "<Types/>")
            document.writestr(
                "word/document.xml",
                "x" * (MAX_DOCX_UNCOMPRESSED_BYTES + 1),
            )

        self.assertLess(len(archive.getvalue()), MAX_RESUME_BYTES)
        response = self.upload("resume.docx", archive.getvalue())
        self.assertEqual(response.status_code, 413)
        self.assertIn("expanded DOCX", response.get_json()["error"])

    def test_non_utf8_text_is_rejected(self):
        response = self.upload("resume.txt", b"Python\xff\xfe")
        self.assertEqual(response.status_code, 400)
        self.assertIn("UTF-8", response.get_json()["error"])

    def test_unknown_city_is_rejected_before_parsing(self):
        response = self.upload("resume.txt", b"Python", city="unknown-city")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
