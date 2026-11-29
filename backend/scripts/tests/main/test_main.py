import pytest

from home.models import HomePage
from scripts.fill_home_page import main


@pytest.mark.django_db
def test_publishes_by_default_and_reports_it(home_page, capsys):
    main(["--site-url", "https://casavia.example"])
    assert "Published the Home page" in capsys.readouterr().out
    assert len(HomePage.objects.get(id=home_page.id).body) == 4


@pytest.mark.django_db
def test_draft_flag_saves_a_draft(home_page, capsys):
    main(["--draft", "--site-url", "https://casavia.example"])
    assert "Saved a draft of the Home page" in capsys.readouterr().out
    assert len(HomePage.objects.get(id=home_page.id).body) == 0


@pytest.mark.django_db
def test_site_url_defaults_to_the_environment(home_page, monkeypatch):
    monkeypatch.setenv("NEXT_PUBLIC_SITE_URL", "https://from-env.example")
    main([])
    hero = HomePage.objects.get(id=home_page.id).body[0].value
    assert hero["primary_cta"]["url"] == "https://from-env.example/guides"
