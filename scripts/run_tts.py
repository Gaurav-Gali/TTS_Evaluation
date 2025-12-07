from transformers import pipeline, SpeechT5Processor, SpeechT5ForTextToSpeech, SpeechT5HifiGan
import torch
import soundfile as sf
import os

def run_tts(model_name, prompt, output_path="audio/output.wav"):
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else "audio", exist_ok=True)
    
    print(f"Loading {model_name} model...")
    print("(First run will download the model - this may take a few minutes)")
    
    try:
        if model_name.lower() == "speecht5":
            processor = SpeechT5Processor.from_pretrained("microsoft/speecht5_tts")
            model = SpeechT5ForTextToSpeech.from_pretrained("microsoft/speecht5_tts")
            vocoder = SpeechT5HifiGan.from_pretrained("microsoft/speecht5_hifigan")
            
            speaker_embeddings = torch.zeros((1, 512))
            inputs = processor(text=prompt, return_tensors="pt")
            speech = model.generate_speech(inputs["input_ids"], speaker_embeddings, vocoder=vocoder)
            
            sf.write(output_path, speech.numpy(), samplerate=16000)
            print(f"✓ Audio saved to: {output_path}")
            return output_path
            
        elif model_name.lower() == "bark":
            synthesiser = pipeline("text-to-speech", "suno/bark-small")
            speech = synthesiser(prompt, forward_params={"do_sample": True})
            sf.write(output_path, speech["audio"][0], samplerate=speech["sampling_rate"])
            print(f"✓ Audio saved to: {output_path}")
            return output_path
            
        elif model_name.lower() == "parler":
            synthesiser = pipeline("text-to-speech", "parler-tts/parler-tts-mini-v1")
            description = "A female speaker delivers a slightly expressive and animated speech with a moderate speed and pitch. The recording is of very high quality, with the speaker's voice sounding clear and very close up."
            speech = synthesiser(prompt, forward_params={"prompt": description})
            sf.write(output_path, speech["audio"][0], samplerate=speech["sampling_rate"])
            print(f"✓ Audio saved to: {output_path}")
            return output_path
            
        elif model_name.lower() == "parler_large":
            synthesiser = pipeline("text-to-speech", "parler-tts/parler-tts-large-v1")
            description = "A professional speaker with a clear, authoritative voice delivers information in a measured and confident tone."
            speech = synthesiser(prompt, forward_params={"prompt": description})
            sf.write(output_path, speech["audio"][0], samplerate=speech["sampling_rate"])
            print(f"✓ Audio saved to: {output_path}")
            return output_path
            
        elif model_name.lower() == "mms":
            synthesiser = pipeline("text-to-speech", "facebook/mms-tts-eng")
            speech = synthesiser(prompt)
            sf.write(output_path, speech["audio"][0], samplerate=speech["sampling_rate"])
            print(f"✓ Audio saved to: {output_path}")
            return output_path
            
        elif model_name.lower() == "xtts_v2":
            # XTTS v2 requires TTS library installation
            try:
                from TTS.api import TTS
                tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
                tts.tts_to_file(text=prompt, file_path=output_path, language="en")
                print(f"✓ Audio saved to: {output_path}")
                return output_path
            except ImportError:
                print("✗ XTTS v2 requires 'TTS' library. Install with: pip install TTS")
                print("  Skipping this model...")
                return None
                
        else:
            print(f"✗ Model '{model_name}' not supported.")
            print("  Supported models: speecht5, bark, parler, parler_large, mms, xtts_v2")
            return None
            
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        return None


# Banking and Insurance test prompts
BANKING_PROMPTS = [
    "Your account balance is $5,432.18. You have two pending transactions.",
    "Payment was successful and the order has been dispatched.",
    "Your credit card ending in 4567 has been charged $89.99 for your recent purchase.",
    "A wire transfer of $1,500 has been initiated to your savings account.",
    "Your loan application has been approved. Please visit our branch to complete the paperwork.",
    "We've detected unusual activity on your account. Please verify your recent transactions.",
    "Your monthly statement is now available. You can view it in your online banking portal.",
    "Thank you for your payment. Your next installment is due on the 15th of next month.",
]

INSURANCE_PROMPTS = [
    "Your insurance claim has been approved. The payment will be processed within 3 business days.",
    "Your policy renewal is due next month. Please review your coverage and make any necessary changes.",
    "We're pleased to inform you that your premium has been reduced by 15% this year.",
    "A claim has been filed for incident number 789456. Our adjuster will contact you within 48 hours.",
    "Your health insurance now covers telemedicine services at no additional cost.",
    "Your auto insurance policy has been updated to include roadside assistance.",
    "Thank you for choosing our life insurance plan. Your coverage begins on January 1st.",
    "Your home insurance claim for water damage has been processed. The settlement amount is $3,200.",
]

SUPPORTED_MODELS = [
    "speecht5",
    "bark",
    "parler",
    "parler_large",
    "mms",
    "xtts_v2",
]


if __name__ == "__main__":
    print("=" * 60)
    print("TTS Model Test - Banking & Insurance Prompts")
    print("=" * 60)
    print()
    
    test_prompts = {
        "banking": BANKING_PROMPTS[1],
        "insurance": INSURANCE_PROMPTS[0],
    }
    
    for category, prompt in test_prompts.items():
        print(f"\n{category.upper()}: {prompt}")
        output_file = f"test_{category}_speecht5.wav"
        result = run_tts("speecht5", prompt, output_file)
        
    print()
    print("=" * 60)
    print("✓ Test complete! Check the audio/ directory for output files.")
    print("=" * 60)