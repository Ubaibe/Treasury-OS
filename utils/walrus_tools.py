import subprocess


def upload_to_walrus(filename):

    result = subprocess.run(
        [
            "walrus.exe",
            "store",
            filename,
            "--epochs",
            "7"
        ],
        capture_output=True,
        text=True
    )

    output = result.stdout

    blob_id = None

    for line in output.splitlines():

        if "Blob ID:" in line:

            blob_id = line.split("Blob ID:")[1].strip()

    return blob_id

def read_blob(blob_id):

    result = subprocess.run(
        [
            "walrus.exe",
            "read",
            blob_id
        ],
        capture_output=True,
        text=True
    )

    return result.stdout


def delete_temp():

    import os

    if os.path.exists("temp_report.txt"):

        os.remove("temp_report.txt")