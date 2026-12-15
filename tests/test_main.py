from app.main import main


def test_main_runs(capsys):
    main()
    captured = capsys.readouterr()
    assert "Fedya workspace is ready." in captured.out
