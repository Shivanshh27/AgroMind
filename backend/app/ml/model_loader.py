import os
import joblib

class ModelLoader:
    _instance = None
    _model = None
    _scaler = None
    _mtime = 0

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        cls._instance._load_artifacts_if_updated()
        return cls._instance

    def _load_artifacts_if_updated(self):
        ml_dir = os.path.dirname(__file__)
        model_path = os.path.join(ml_dir, "crop_model.joblib")
        scaler_path = os.path.join(ml_dir, "scaler.joblib")

        if os.path.exists(model_path) and os.path.exists(scaler_path):
            current_mtime = os.path.getmtime(model_path)
            if current_mtime > self._mtime or self._model is None:
                self._model = joblib.load(model_path)
                self._scaler = joblib.load(scaler_path)
                self._mtime = current_mtime
                print(f"✅ Loaded updated model into memory. Available crops ({len(self._model.classes_)}): {list(self._model.classes_)}")
        else:
            print("⚠️ ML model artifacts not found in backend/app/ml/.")

    @property
    def model(self):
        return self._model

    @property
    def scaler(self):
        return self._scaler
