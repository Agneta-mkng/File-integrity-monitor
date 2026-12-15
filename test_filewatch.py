import filewatch

def test_added_file(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    old = filewatch.snapshot(tmp_path)
    (tmp_path / "b.txt").write_text("new file")
    new = filewatch.snapshot(tmp_path)
    added, deleted, modified = filewatch.compare(old, new)
    assert added == {"b.txt"}
    assert deleted == set()
    assert modified == []

def test_unchanged_folder(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    old = filewatch.snapshot(tmp_path)
    new = filewatch.snapshot(tmp_path)
    added, deleted, modified = filewatch.compare(old, new)
    assert added == set()
    assert deleted == set()
    assert modified == []

def test_modified_file(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    old = filewatch.snapshot(tmp_path)
    (tmp_path / "a.txt").write_text("changed")
    new = filewatch.snapshot(tmp_path)
    added, deleted, modified = filewatch.compare(old, new)
    assert added == set()
    assert deleted == set()
    assert modified == ["a.txt"]

def test_deleted_file(tmp_path):
    (tmp_path / "a.txt").write_text("hello")
    (tmp_path / "b.txt").write_text("world")
    old = filewatch.snapshot(tmp_path)
    (tmp_path / "b.txt").unlink()
    new = filewatch.snapshot(tmp_path)
    added, deleted, modified = filewatch.compare(old, new)
    assert added == set()
    assert deleted == {"b.txt"}
    assert modified == []

def test_subfolder_included(tmp_path):
    (tmp_path / "sub").mkdir()
    (tmp_path / "sub" / "c.txt").write_text("deep")
    snap = filewatch.snapshot(tmp_path)
    assert "sub/c.txt" in snap