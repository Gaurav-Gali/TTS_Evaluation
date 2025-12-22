import sounddevice as sd
import soundfile as sf
from rich.console import Console
from typing import Dict
import librosa
import numpy as np
from exec.compute import Compute
import uuid
from db.evaluation_repository import EvaluationRepository

class Metrics:
    def __init__(self):
        pass

    @staticmethod
    def play(audio_path: str):
        console = Console()
        data, samplerate = sf.read(audio_path)
        console.print(f"[cyan]Playing audio:[/cyan] {audio_path}")
        sd.play(data, samplerate)
        sd.wait()

    
    @staticmethod
    def get_audio(model:str = "reference"):
        import os
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        base_path = os.path.join(project_root, "audio_outputs", model)
        result = {}
        
        if not os.path.exists(base_path):
            return result
        
        for category_type in os.listdir(base_path):
            category_type_path = os.path.join(base_path, category_type)
            if not os.path.isdir(category_type_path):
                continue
            
            if category_type not in result:
                result[category_type] = {}
            
            for category in os.listdir(category_type_path):
                category_path = os.path.join(category_type_path, category)
                if not os.path.isdir(category_path):
                    continue
                
                if category not in result[category_type]:
                    result[category_type][category] = {}
                
                for gender in os.listdir(category_path):
                    gender_path = os.path.join(category_path, gender)
                    if not os.path.isdir(gender_path):
                        continue
                    
                    audio_files = []
                    for file in os.listdir(gender_path):
                        file_path = os.path.join(gender_path, file)
                        if os.path.isfile(file_path):
                            audio_files.append(file_path)
                    
                    result[category_type][category][gender] = sorted(audio_files)
        
        return result

    @staticmethod
    def get_audio_by_category(model:str = "reference", category_type:str = "core"):
        import os
        project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        base_path = os.path.join(project_root, "audio_outputs", model, category_type)
        result = {}
        
        if not os.path.exists(base_path):
            return result
        
        for category in os.listdir(base_path):
            category_path = os.path.join(base_path, category)
            if not os.path.isdir(category_path):
                continue
            
            if category not in result:
                result[category] = {}
            
            for gender in os.listdir(category_path):
                gender_path = os.path.join(category_path, gender)
                if not os.path.isdir(gender_path):
                    continue
                
                audio_files = []
                for file in os.listdir(gender_path):
                    file_path = os.path.join(gender_path, file)
                    if os.path.isfile(file_path):
                        audio_files.append(file_path)
                
                result[category][gender] = sorted(audio_files)
        
        return result
    
    @staticmethod
    def compute(ref_path: str, gen_path: str) -> Dict[str, float]:
        ref_audio, _ = librosa.load(ref_path, sr=16000)
        gen_audio, _ = librosa.load(gen_path, sr=16000)

        computed_metrics = {
            "similarity": Compute.similarity(ref_audio, gen_audio),
            "mcd": Compute.mcd(ref_audio, gen_audio),
            "mfcc_l2": Compute.mfcc_l2(ref_audio, gen_audio),
            "pitch_mae": Compute.pitch_mae(ref_audio, gen_audio),
            "duration_diff": Compute.duration_diff(ref_audio, gen_audio),
            "rms_diff": Compute.rms_diff(ref_audio, gen_audio),
        }

        return computed_metrics
    
    @staticmethod
    def compute_all(
        *,
        ref_audio: Dict,
        gen_audio: Dict,
        model_id: str,
        evaluations_repo: EvaluationRepository,
    ):
        for category_group in ref_audio:
            if category_group not in gen_audio:
                raise ValueError(
                    f"Missing category_group in gen_audio: {category_group}"
                )

            for category in ref_audio[category_group]:
                if category not in gen_audio[category_group]:
                    raise ValueError(
                        f"Missing category in gen_audio: "
                        f"{category_group}/{category}"
                    )

                for gender in ref_audio[category_group][category]:
                    if gender not in gen_audio[category_group][category]:
                        raise ValueError(
                            f"Missing gender in gen_audio: "
                            f"{category_group}/{category}/{gender}"
                        )

                    ref_list = ref_audio[category_group][category][gender]
                    gen_list = gen_audio[category_group][category][gender]

                    if len(ref_list) != len(gen_list):
                        raise ValueError(
                            f"Audio count mismatch for "
                            f"{category_group}/{category}/{gender}: "
                            f"{len(ref_list)} ref vs {len(gen_list)} gen"
                        )

                    for idx, (ref_path, gen_path) in enumerate(
                        zip(ref_list, gen_list)
                    ):
                        raw_metrics = Metrics.compute(
                            ref_path=ref_path,
                            gen_path=gen_path,
                        )

                        evaluations_repo.add({
                            "eval_id": str(uuid.uuid4()),
                            "model_id": model_id,
                            "category": category,
                            "category_group": category_group,
                            "voice": gender,
                            "prompt_id": f"{category}_{gender}_{idx+1}",
                            **raw_metrics,
                            "normalized_score": None,
                            "grade": None,
                        })

