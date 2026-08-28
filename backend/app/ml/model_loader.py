import os
import joblib

class ModelLoader:
    _instance = None
    _model = None
    _scaler = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
            cls._instance._load_artifacts()
        return cls._instance

    def _load_artifacts(self):
        ml_dir = os.path.dirname(__file__)
        model_path = os.path.join(ml_dir, "crop_model.joblib")
        scaler_path = os.path.join(ml_dir, "scaler.joblib")

        if os.path.exists(model_path) and os.path.exists(scaler_path):
            self._model = joblib.load(model_path)
            self._scaler = joblib.load(scaler_path)
            print("✅ Loaded AgroMind Random Forest model & scaler into memory.")
        else:
            print("⚠️ ML model artifacts not found in backend/app/ml/. Fallback enabled.")

    @property
    def model(self):
        return self._model

    @property
    def scaler(self):
        return self._scaler
