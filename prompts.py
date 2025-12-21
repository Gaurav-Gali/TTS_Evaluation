class Prompts:
    @staticmethod
    def core() -> dict[str, list[str]]:
        prompts = {
            "pronunciation_accuracy": [
                "Please confirm your appointment scheduled for next Monday at ten thirty a.m.",
                "The package will arrive between Wednesday and Friday next week."
            ],

            "pauses_timing": [
                "I will check your request… please hold for a moment.",
                "Let me look into this for you. One moment, please."
            ],

            "punctuation_prosody": [
                "If you need help, please let me know.",
                "Could you confirm your email address?"
            ],

            "natural_conversational_flow": [
                "I understand your concern, and I’ll do my best to help you.",
                "Let’s go through this step by step."
            ],

            "audio_cleanliness_stability": [
                "This is a system message for quality assurance purposes.",
                "Your call may be recorded for training and monitoring."
            ]
        }

        return prompts

    @staticmethod
    def task_specific() -> dict[str, list[str]]:
        prompts = {
            "information_request": [
                "May I have your account number, please?",
                "Could you provide the order identification number?"
            ],

            "clarification_repetition": [
                "Sorry, could you please repeat that?",
                "I didn’t quite catch that. Can you say it again, please?"
            ],

            "confirmation_verification": [
                "Just to confirm, your appointment is scheduled for Friday at two p.m.",
                "Let me repeat the reference number to make sure it’s correct."
            ],

            "numbers_spelling_references": [
                "Your reference number is A B seven four nine two.",
                "That’s two zero five, not two five."
            ],

            "assurance_resolution": [
                "I understand the issue, and we will resolve this as soon as possible.",
                "Thank you for your patience. We appreciate your understanding."
            ],

            "escalation_transfer": [
                "I’ll transfer your call to a supervisor now.",
                "Please stay on the line while I connect you."
            ],

            "closing_signoff": [
                "Is there anything else I can help you with today?",
                "Thank you for calling. Have a great day."
            ]
        }

        return prompts
