from __future__ import annotations

import csv
import io
from dataclasses import dataclass

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates


app = FastAPI(title="AI Test Case Generator")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@dataclass(frozen=True)
class TestCase:
    category: str
    title: str
    example_data: dict[str, str]
    steps: str
    expected_result: str
    priority: str
    risk_score: int
    failure_impact: str


def clean_requirement(requirement: str) -> str:
    return " ".join(requirement.strip().split())


def generate_test_cases(requirement: str) -> list[TestCase]:
    """Generate practical starter test cases from a plain-language requirement."""
    requirement = clean_requirement(requirement)
    subject = requirement.rstrip(".")

    return [
        TestCase(
            category="Positive",
            title="Valid requirement flow works successfully",
            example_data={
                "username": "priya.sharma@example.com",
                "password": "ValidPass#2026",
                "otp": "482913",
            },
            steps=f"Use valid inputs and follow the expected user flow for: {subject}.",
            expected_result="The system completes the action successfully and shows a clear confirmation.",
            priority="High",
            risk_score=8,
            failure_impact="Users cannot complete the primary workflow, causing direct loss of trust and task completion.",
        ),
        TestCase(
            category="Positive",
            title="Saved data is displayed correctly",
            example_data={
                "username": "qa.user@example.com",
                "password": "SavedData#42",
                "otp": "739204",
            },
            steps=f"Complete the flow for: {subject}. Then reopen or refresh the relevant screen.",
            expected_result="The saved or generated information appears accurately without missing fields.",
            priority="Medium",
            risk_score=6,
            failure_impact="Users may see stale or incorrect data, leading to repeated actions or support requests.",
        ),
        TestCase(
            category="Negative",
            title="Required input is missing",
            example_data={
                "username": "",
                "password": "",
                "otp": "",
            },
            steps=f"Try to perform the action for: {subject} while leaving required fields blank.",
            expected_result="The system blocks the action and shows helpful validation messages.",
            priority="High",
            risk_score=7,
            failure_impact="Incomplete records or broken sessions may be created if validation is bypassed.",
        ),
        TestCase(
            category="Negative",
            title="Invalid input is rejected",
            example_data={
                "username": "not-an-email",
                "password": "123",
                "otp": "12AB",
            },
            steps=f"Enter invalid, incomplete, or unsupported values while testing: {subject}.",
            expected_result="The system rejects invalid data without saving incorrect information.",
            priority="High",
            risk_score=8,
            failure_impact="Invalid data can corrupt downstream workflows, reporting, or authentication checks.",
        ),
        TestCase(
            category="Edge",
            title="Minimum and maximum length values are handled",
            example_data={
                "username": "a@b.co",
                "password": "P@ssw0rd" * 8,
                "otp": "000000",
            },
            steps=f"Test the flow for {subject} with very short values and very long values.",
            expected_result="The system handles boundary values gracefully without layout or processing issues.",
            priority="Medium",
            risk_score=5,
            failure_impact="Boundary values may break validation, page layout, storage limits, or integrations.",
        ),
        TestCase(
            category="Edge",
            title="Repeated action does not create duplicate problems",
            example_data={
                "username": "repeat.user@example.com",
                "password": "Repeat#2026",
                "otp": "111111",
            },
            steps=f"Perform the same action multiple times quickly for: {subject}.",
            expected_result="The system remains stable and prevents unwanted duplicate records or actions.",
            priority="Medium",
            risk_score=6,
            failure_impact="Duplicate submissions can create duplicate records, duplicate notifications, or inconsistent state.",
        ),
        TestCase(
            category="Security",
            title="Script injection is not executed",
            example_data={
                "username": "<script>alert('test')</script>",
                "password": "Script#2026",
                "otp": "654321",
            },
            steps=f"Enter text like <script>alert('test')</script> in fields related to: {subject}.",
            expected_result="The system treats the input as text and does not execute scripts.",
            priority="High",
            risk_score=10,
            failure_impact="Successful script injection can expose user data, sessions, or administrative actions.",
        ),
        TestCase(
            category="Security",
            title="Unauthorized access is blocked",
            example_data={
                "username": "unauthorized.user@example.com",
                "password": "WrongRole#2026",
                "otp": "908172",
            },
            steps=f"Try to access or modify data related to {subject} without proper login or permission.",
            expected_result="The system denies access and does not expose private data.",
            priority="High",
            risk_score=9,
            failure_impact="Unauthorized access can expose private data or allow changes outside the user's permissions.",
        ),
    ]


@app.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "requirement": "", "test_cases": [], "error": ""},
    )


@app.post("/generate", response_class=HTMLResponse)
async def generate(request: Request, requirement: str = Form(...)) -> HTMLResponse:
    requirement = clean_requirement(requirement)
    if not requirement:
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "requirement": "",
                "test_cases": [],
                "error": "Please enter a software requirement.",
            },
        )

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "requirement": requirement,
            "test_cases": generate_test_cases(requirement),
            "error": "",
        },
    )


@app.post("/download-csv")
async def download_csv(requirement: str = Form(...)) -> StreamingResponse:
    requirement = clean_requirement(requirement)
    test_cases = generate_test_cases(requirement)

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(
        [
            "Requirement",
            "Category",
            "Title",
            "Example Data",
            "Steps",
            "Expected Result",
            "Priority",
            "Risk Score",
            "Failure Impact",
        ]
    )

    for test_case in test_cases:
        example_data = "; ".join(
            f"{field}: {value}" for field, value in test_case.example_data.items()
        )
        writer.writerow(
            [
                requirement,
                test_case.category,
                test_case.title,
                example_data,
                test_case.steps,
                test_case.expected_result,
                test_case.priority,
                test_case.risk_score,
                test_case.failure_impact,
            ]
        )

    output.seek(0)
    headers = {"Content-Disposition": 'attachment; filename="test_cases.csv"'}
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers=headers,
    )
