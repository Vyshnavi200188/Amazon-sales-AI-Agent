from rag.preprocess import preprocess_text
from rag.rag_engine import SimpleRAG
from agent.sales_agent import AmazonSalesAgent

with open("data/amazon_corpus.txt", "r", encoding="utf-8") as f:
    corpus = f.read()

chunks = preprocess_text(corpus)
rag = SimpleRAG(chunks)
agent = AmazonSalesAgent(rag)

proposal = input("Enter proposal: ")
ok, context = agent.evaluate_proposal(proposal)

if ok:
    result = agent.generate_proposal(proposal, context)
    agent.save_pdf(result)
    print("✅ Proposal generated & saved")
else:
    print("❌ Proposal does not suit Amazon")
