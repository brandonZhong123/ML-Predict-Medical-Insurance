import tarfile
import pathlib as Path
import urllib.request
import pandas as pd
def load_data(path, url, csv_path):

    # Opens path and allows user to manipulate
    tarball_path = Path(path)

    # Checks if there is a dataset already in the path 
    # If theres not
    if not tarball_path.is_file():
        # Create a directory and parent directories if not there
        tarball_path.parent.mkdir(parents=True, exist_ok=True)

        # Retrieve url and put in the path
        urllib.request.urlretrieve(url, tarball_path)

        # Open the file where it is
        with tarfile.open(tarball_path) as data_tarball:
            # Extract all the data
            data_tarball.extractall(path="datasets")

    # Return as a panda data frame after reading the csv
    return pd.read_csv(Path(csv_path))

data = load_data()

data.head()
data.info()
data["feature"].value_counts()
data.describe()
data.hist(bins, fig_size)







