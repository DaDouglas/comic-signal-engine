from scoring import label_from_cluster

def test_high_cluster():
    assert label_from_cluster(2) == "High (proxy)"

def test_low_cluster():
    assert label_from_cluster(0) == "Low (proxy)"

def test_medium_cluster():
    assert label_from_cluster(1) == "Medium (proxy)"
