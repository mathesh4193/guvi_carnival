import json

class LLMEngine:
    def __init__(self, provider="openai", api_key=None):
        self.provider = provider
        self.api_key = api_key
        self.client = None
        
        if self.provider == "openai" and self.api_key:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except ImportError:
                print("OpenAI library not installed.")
        elif self.provider == "anthropic" and self.api_key:
             try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=self.api_key)
             except ImportError:
                print("Anthropic library not installed.")

    
    def analyze_contract(self, text):
        """
        Analyzes the contract text for risks, summary, and plain language explanation.
        """
        if self.provider == "openai" and self.client:
            return self._openai_analysis(text)
        elif self.provider == "anthropic" and self.client:
            return self._anthropic_analysis(text)
        
        # Default fallback to mock
        return self._mock_analysis(text)

    def _openai_analysis(self, text):
        prompt = f"""
        You are a legal expert AI. Analyze the following contract text.
        If the contract is in Hindi, translate the insights into English.
        Provide the output in valid JSON format with the following keys:
        - "summary": A plain language summary of the contract (in English).
        - "risk_score": An integer from 0-100 indicating overall risk (0=safe, 100=dangerous).
        - "risks": A list of objects, each with "clause" (original quote), "risk_level" (High/Medium/Low), and "explanation" (in English).
        - "entities": A list of extracted entities (parties, dates, amounts).
        - "suggestions": Negotiation suggestions (in English).

        Contract Text:
        {text[:15000]} 
        """
        # Truncate text to fit context window if necessary (simple approach)

        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a helpful legal assistant. Output valid JSON only."},
                    {"role": "user", "content": prompt}
                ],
                response_format={ "type": "json_object" }
            )
            content = response.choices[0].message.content
            return json.loads(content)
        except Exception as e:
            return {
                "summary": f"Error calling OpenAI: {str(e)}",
                "risk_score": 0,
                "risks": []
            }

    def _anthropic_analysis(self, text):
         # Similar implementation for Claude
         # Simplified for now to return mock if not fully implemented or error
         return self._mock_analysis(text)

    def _mock_analysis(self, text):
        """
        Returns dummy data for testing UI without API costs.
        """
        return {
            "summary": "This is a mock summary of the contract. The contract appears to be a standard service agreement. (Mock Mode)",
            "risk_score": 75,
            "risks": [
                {"clause": "Termination for Convenience", "risk_level": "High", "explanation": "Allows the other party to end the contract without cause."},
                {"clause": "Indemnity", "risk_level": "Medium", "explanation": "Broad indemnity clause could lead to unlimited liability."},
                {"clause": "Governing Law", "risk_level": "Low", "explanation": "Jurisdiction is set to a neutral location."}
            ],
            "entities": ["Party A", "Party B", "Date: 2023-01-01"],
            "suggestions": "Negotiate a cure period for termination."
        }

    def generate_template(self, template_type, requirements):
        """
        Generates a contract template based on type and requirements.
        """
        if self.provider == "openai" and self.client:
            return self._openai_template(template_type, requirements)
        # Add anthropic here if needed
        
        return self._mock_template(template_type, requirements)

    def _openai_template(self, template_type, requirements):
        prompt = f"""
        Generate a standardized, SME-friendly contract template for a "{template_type}".
        Specific requirements: {requirements}
        Ensure the language is simple and clear.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": "You are a legal expert AI. Generate a contract template."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating template: {str(e)}"

    def _mock_template(self, template_type, requirements):
        return f"""
        **{template_type.upper()} TEMPLATE (MOCK)**
        
        This Agreement is made on [DATE] between:
        
        1. [PARTY A Name] (The Provider)
        2. [PARTY B Name] (The Client)
        
        **1. Services**
        The Provider agrees to deliver the following services: {requirements if requirements else "[Insert Services Here]"}
        
        **2. Payment**
        The Client agrees to pay [AMOUNT] within [DAYS] days of invoice.
        
        **3. Termination**
        Either party may terminate with 30 days notice.
        
        (This is a generated mock template for demonstration.)
        """
