from cells_analysis import load_samples


def test_load_samples_case1(tmp_path):
    csv = "SampleA,10,12,14,16\nSampleB,5,7,9,11\n"
    file_path = tmp_path / "samples.csv"
    file_path.write_text(csv)
    expected = {"SampleA": [10, 12, 14, 16], "SampleB": [5, 7, 9, 11]}
    assert load_samples(file_path) == expected


def test_load_samples_case2(tmp_path):
    csv = "S1,1,2\nS2,4,5\nS3,2,4\n"
    file_path = tmp_path / "samples.csv"
    file_path.write_text(csv)
    expected = {"S1": [1, 2], "S2": [4, 5], "S3": [2, 4]}
    assert load_samples(file_path) == expected
