from sentence_transformers import SentenceTransformer
print('Downloading multilingual MiniLM (~500MB)...')
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
vec = model.encode(['动作电位是细胞受刺激后膜电位的快速倒转'])
print('OK, vector dim =', len(vec[0]))
