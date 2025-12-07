# TTS Evaluation - Local Execution

Run Text-to-Speech models **locally** with banking and insurance test prompts.

## Quick Start

### 1. Install Dependencies

```bash
uv sync
```

### 2. Run Quick Test

```bash
uv run python scripts/run_tts.py
```

### 3. Test All Models

```bash
uv run python test_all_models.py
```

## Supported Models

| Model          | Status              | Speed       | Quality              | Notes                   |
| -------------- | ------------------- | ----------- | -------------------- | ----------------------- |
| `speecht5`     | ✅ Working          | ⚡⚡⚡ Fast | ⭐⭐⭐ Good          | Recommended             |
| `mms`          | ✅ Working          | ⚡⚡⚡ Fast | ⭐⭐⭐ Good          | Multilingual            |
| `bark`         | ✅ Working          | 🐌 Slow     | ⭐⭐⭐⭐⭐ Excellent | Expressive              |
| `parler`       | ⚠️ Requires Update  | ⚡⚡ Fast   | ⭐⭐⭐⭐ High        | Need transformers>=4.46 |
| `parler_large` | ⚠️ Requires Update  | 🐌 Slow     | ⭐⭐⭐⭐⭐ Excellent | Need transformers>=4.46 |
| `xtts_v2`      | ⚠️ Requires TTS lib | ⚡⚡ Fast   | ⭐⭐⭐⭐ High        | `pip install TTS`       |

**Currently Working:** SpeechT5, MMS, Bark

## Test Prompts

### Banking (8 prompts)

- Account balance notifications
- Payment confirmations
- Loan approvals
- Transaction alerts
- Statement notifications

### Insurance (8 prompts)

- Claim approvals
- Policy renewals
- Premium updates
- Coverage notifications

## Usage Examples

### Basic Usage

```python
from scripts.run_tts import run_tts

# Generate speech
run_tts("speecht5", "Payment was successful.", "audio/output.wav")
```

### Test All Models

```python
# Run comprehensive test
python test_all_models.py

# Test one model with all prompts
python test_all_models.py --all-prompts speecht5
```

### Use Banking/Insurance Prompts

```python
from scripts.run_tts import BANKING_PROMPTS, INSURANCE_PROMPTS, run_tts

# Use a banking prompt
prompt = BANKING_PROMPTS[0]
run_tts("mms", prompt, "audio/banking_test.wav")

# Use an insurance prompt
prompt = INSURANCE_PROMPTS[0]
run_tts("speecht5", prompt, "audio/insurance_test.wav")
```

## Output

All audio files are saved in the `audio/` directory:

- `test_banking_speecht5.wav` - Banking prompt with SpeechT5
- `test_insurance_speecht5.wav` - Insurance prompt with SpeechT5
- `{model}_{category}_{id}.wav` - Comprehensive test outputs

## Performance

- **SpeechT5**: ~2-3 seconds per generation (CPU)
- **MMS**: ~2-3 seconds per generation (CPU)
- **Bark**: ~10-15 seconds per generation (CPU)

## Models Not Yet Supported

The following models require additional setup or aren't readily available:

- **StyleTTS_v2**: Requires custom GitHub repo setup
- **MetaVoice**: Requires 12GB VRAM + custom setup
- **Orpheus_3B**: Not available via transformers
- **MeloTTS**: Requires custom installation
- **xVASynth_v3**: Game-specific, not general TTS
- **HierSpeech++**: Research model, complex setup
- **Spark-TTS**: Not publicly available
- **OpenVoice_v2**: Requires custom setup

These can be added if needed, but require significant additional dependencies.

## System Requirements

- **Python**: 3.10+
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2-3GB for models
- **CPU**: Any modern CPU (GPU optional)

## Troubleshooting

### Parler Models Not Working

Update transformers:

```bash
pip install --upgrade transformers
```

### Out of Memory

Use smaller models:

```python
run_tts("speecht5", text, "output.wav")  # Smallest
run_tts("mms", text, "output.wav")       # Also small
```

### Slow Generation

- Normal on CPU
- Use SpeechT5 or MMS for fastest results
- Consider GPU for faster inference

## Development

Run quick test:

```bash
uv run python scripts/run_tts.py
```

Test all models:

```bash
uv run python test_all_models.py
```

Test specific model with all prompts:

```bash
uv run python test_all_models.py --all-prompts speecht5
```
