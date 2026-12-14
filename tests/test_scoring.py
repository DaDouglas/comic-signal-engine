from scoring import label_from_cluster

def test_high_cluster():
    assert label_from_cluster(2) == "High (proxy)"
