from shared_utils.paths import repository_root


def test_repository_root_contains_readme() -> None:
    assert (repository_root() / "README.md").is_file()
