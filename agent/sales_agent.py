import numpy as np
from transformers import pipeline
from fpdf import FPDF

class AmazonSalesAgent:
    def __init__(self, rag):
        self.rag = rag
        self.llm = pipeline("text-generation",model="distilgpt2",pad_token_id=50256)


    def evaluate_proposal(self, proposal):
      docs, scores = self.rag.retrieve(proposal,top_k=3)
      if np.mean(scores) < 0.25:
        return False, None
      return True, docs

    def generate_proposal(self, proposal, context):

      def truncate(text, n=180):
          return text[:n]

      context_block = "\n".join([truncate(c) for c in context[:2]])

      sections = [
          "Executive Summary",
          "Strategic Alignment with Amazon",
          "Proposed Solution Architecture",
          "Key Business Benefits",
          "Implementation Roadmap",
          "Pricing & Cost Model",
          "Risk, Security & Compliance",
          "Conclusion and Next Steps"
      ]

      proposal_text = "AMAZON SALES PROPOSAL\n\n"

      for i, section in enumerate(sections, 1):
          prompt = f"""
            You are a professional enterprise sales consultant.

            Amazon Context:
            {context_block}

            Client Proposal:
            {proposal}

            Write a detailed paragraph (3–5 sentences) for the section:
            "{section}"

            Be specific to Amazon and AWS.
            """

          section_output = self.llm(
              prompt,
              max_new_tokens=120
          )[0]["generated_text"]

          # Keep only the generated part
          section_output = section_output.replace(prompt, "").strip()

          proposal_text += f"{i}. {section}\n{section_output}\n\n"

      return proposal_text.strip()




    def clean_llm_output(self, text):
      lines = text.splitlines()
      cleaned = []
      for line in lines:
          if "Privacy Policy" in line or "Conditions of Use" in line:
              continue
          cleaned.append(line.strip())
      return "\n".join(cleaned)



    def save_pdf(self, text):
      pdf = FPDF()
      pdf.add_page()
      pdf.set_font("Arial", "B", 14)
      pdf.cell(0, 10, "Amazon Sales Proposal", ln=True)

      pdf.set_font("Arial", size=11)
      clean_text = text.encode("latin-1", "ignore").decode("latin-1")

      for line in clean_text.split("\n"):
          if line.strip().startswith(("1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.")):
              pdf.ln(4)
              pdf.set_font("Arial", "B", 12)
              pdf.multi_cell(0, 8, line)
              pdf.set_font("Arial", size=11)
          else:
              pdf.multi_cell(0, 8, line)

      pdf.output("amazon_proposal.pdf")

