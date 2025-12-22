import sounddevice as sd
import soundfile as sf

class Metrics:
    def __init__(self):
        pass

    @staticmethod
    def play(audio_path:str):
        data, samplerate = sf.read(audio_path)
        sd.play(data, samplerate)
        sd.wait()
    
    @staticmethod
    def get_audio(model:str = "reference"):
        import os
        base_path = f"audio_outputs/{model}"
        result = {}
        
        if not os.path.exists(base_path):
            return result
        
        for category in os.listdir(base_path):
            category_path = os.path.join(base_path, category)
            if not os.path.isdir(category_path):
                continue
            
            for metric in os.listdir(category_path):
                metric_path = os.path.join(category_path, metric)
                if not os.path.isdir(metric_path):
                    continue
                
                if metric not in result:
                    result[metric] = {}
                
                for gender in os.listdir(metric_path):
                    gender_path = os.path.join(metric_path, gender)
                    if not os.path.isdir(gender_path):
                        continue
                    
                    audio_files = []
                    for file in os.listdir(gender_path):
                        file_path = os.path.join(gender_path, file)
                        if os.path.isfile(file_path):
                            audio_files.append(file_path)
                    
                    result[metric][gender] = sorted(audio_files)
        
        return result

    @staticmethod
    def get_audio_by_category(model:str = "reference", category:str = "core"):
        import os
        base_path = f"audio_outputs/{model}/{category}"
        result = {}
        
        if not os.path.exists(base_path):
            return result
        
        for metric in os.listdir(base_path):
            metric_path = os.path.join(base_path, metric)
            if not os.path.isdir(metric_path):
                continue
            
            if metric not in result:
                result[metric] = {}
            
            for gender in os.listdir(metric_path):
                gender_path = os.path.join(metric_path, gender)
                if not os.path.isdir(gender_path):
                    continue
                
                audio_files = []
                for file in os.listdir(gender_path):
                    file_path = os.path.join(gender_path, file)
                    if os.path.isfile(file_path):
                        audio_files.append(file_path)
                
                result[metric][gender] = sorted(audio_files)
        
        return result