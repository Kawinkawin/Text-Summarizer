from transformers import T5ForConditionalGeneration, T5Tokenizer

class Summarizer:
    def __init__(self):
        self.model_name = ""
        # Use T5 tokenizer and model
        self.tokenizer = T5Tokenizer.from_pretrained(self.model_name)
        self.model = T5ForConditionalGeneration.from_pretrained(self.model_name)

    def summarize(self, text, max_len=130, min_len=30):
        # T5 requires prefix "summarize: " before text
        inputs = self.tokenizer("summarize: " + text, return_tensors="pt", max_length=512, truncation=True)
        summary_ids = self.model.generate(
            inputs["input_ids"],
            max_length=max_len,
            min_length=min_len,
            length_penalty=2.0,
            num_beams=4,
            early_stopping=True
        )
        return self.tokenizer.decode(summary_ids[0], skip_special_tokens=True)
