
import builtins

import main


def test_application_handles_gemini_failure(monkeypatch, capsys):

    def fake_input():
        return next(inputs)

    inputs = iter([
        (
            "Junior AI Engineer with Python, "
            "LangChain, APIs and automation experience."
        ),
        "END"
    ])

    def fake_analysis(job_description):
        raise RuntimeError("Simulated Gemini connection failure")

    monkeypatch.setattr(builtins, "input", fake_input)
    monkeypatch.setattr(main, "analyse_vacancy", fake_analysis)

    main.main()

    captured = capsys.readouterr()

    assert "Unexpected application error:" in captured.out
    assert "Simulated Gemini connection failure" in captured.out
