import sys
import os
import pickle

def save_model(model, filename="model.pkl"):
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    artifacrs_dir = os.path.join(root_dir, "artifacts")
    os.makedirs(artifacrs_dir, exist_ok=True)
    file_path = os.path.join(artifacrs_dir, filename)

    with open(file_path, mode='wb') as f:
        pickle.dump(model, f)

    return f"Model has been saved to {file_path} successfully"
        