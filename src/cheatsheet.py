'''
Just a place where I can keep a library of functions and play 
around.
'''

from pathlib import Path # remember path is part of path lib
import pandas as pd
import urllib
import numpy as np
import tarfile
from sklearn.model_selection import train_test_split

def load_data(path, url, csv_url):
    tarball_path = Path(path)

    if not tarball_path.is_file():
        tarball_path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, tarball_path)

        with tarfile.open(tarball_path) as data_tarball:
            data_tarball.extractall(path="datasets")

    return pd.read_csv(csv_url)


train_test, test_set = train_test_split(
    data=data
    test_size=0.2
    stratify=strata
    random_state=42
)





        
