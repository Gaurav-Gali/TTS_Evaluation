import numpy as np
import librosa
import torch
from scipy.spatial.distance import cosine, euclidean
from fastdtw import fastdtw
from transformers import Wav2Vec2Model, Wav2Vec2Processor


class Compute:
    _processor = Wav2Vec2Processor.from_pretrained(
        "facebook/wav2vec2-base-960h"
    )
    _wav2vec = Wav2Vec2Model.from_pretrained(
        "facebook/wav2vec2-base-960h"
    )
    _wav2vec.eval()

    @staticmethod
    def _wav2vec_embed(audio: np.ndarray) -> np.ndarray:
        inputs = Compute._processor(
            audio,
            sampling_rate=16000,
            return_tensors="pt",
            padding=True
        )

        with torch.no_grad():
            outputs = Compute._wav2vec(**inputs)

        emb = outputs.last_hidden_state.mean(dim=1)
        return emb.squeeze().cpu().numpy()

    # Similarity
    @staticmethod
    def similarity(
        ref_audio: np.ndarray,
        gen_audio: np.ndarray
    ) -> float:
        ref_emb = Compute._wav2vec_embed(ref_audio)
        gen_emb = Compute._wav2vec_embed(gen_audio)
        return float(1.0 - cosine(ref_emb, gen_emb))

    # MCD
    @staticmethod
    def mcd(
        ref_audio: np.ndarray,
        gen_audio: np.ndarray,
        sr: int = 16000,
        n_mfcc: int = 13
    ) -> float:
        mfcc_ref = librosa.feature.mfcc(
            y=ref_audio, sr=sr, n_mfcc=n_mfcc
        ).T
        mfcc_gen = librosa.feature.mfcc(
            y=gen_audio, sr=sr, n_mfcc=n_mfcc
        ).T

        dist, path = fastdtw(mfcc_ref, mfcc_gen, dist=euclidean)

        # Standard MCD scaling
        mcd = (10.0 / np.log(10)) * np.sqrt(2) * (dist / len(path))
        return float(mcd)

    # MFCC L2
    @staticmethod
    def mfcc_l2(
        ref_audio: np.ndarray,
        gen_audio: np.ndarray,
        sr: int = 16000,
        n_mfcc: int = 20
    ) -> float:
        mfcc_ref = librosa.feature.mfcc(
            y=ref_audio, sr=sr, n_mfcc=n_mfcc
        )
        mfcc_gen = librosa.feature.mfcc(
            y=gen_audio, sr=sr, n_mfcc=n_mfcc
        )

        min_frames = min(mfcc_ref.shape[1], mfcc_gen.shape[1])
        diff = mfcc_ref[:, :min_frames] - mfcc_gen[:, :min_frames]

        return float(np.linalg.norm(diff))

    # Pitch MAE
    @staticmethod
    def pitch_mae(
        ref_audio: np.ndarray,
        gen_audio: np.ndarray,
        sr: int = 16000
    ) -> float:
        f0_ref = librosa.yin(
            ref_audio, fmin=50, fmax=400, sr=sr
        )
        f0_gen = librosa.yin(
            gen_audio, fmin=50, fmax=400, sr=sr
        )

        # Align lengths
        min_len = min(len(f0_ref), len(f0_gen))
        f0_ref = f0_ref[:min_len]
        f0_gen = f0_gen[:min_len]

        # Remove unvoiced frames
        mask = (f0_ref > 0) & (f0_gen > 0)

        if not np.any(mask):
            return float("inf")

        return float(np.mean(np.abs(f0_ref[mask] - f0_gen[mask])))

    # Duration diff
    @staticmethod
    def duration_diff(
        ref_audio: np.ndarray,
        gen_audio: np.ndarray,
        sr: int = 16000
    ) -> float:

        return abs(len(ref_audio) - len(gen_audio)) / sr

    # RMS energy diff
    @staticmethod
    def rms_diff(
        ref_audio: np.ndarray,
        gen_audio: np.ndarray
    ) -> float:
        rms_ref = np.mean(librosa.feature.rms(y=ref_audio))
        rms_gen = np.mean(librosa.feature.rms(y=gen_audio))
        return float(abs(rms_ref - rms_gen))
