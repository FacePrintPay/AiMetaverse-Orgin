from fastapi import FastAPI
app=FastAPI(title='AiMetaverse-Orgin')
@app.get('/api/health')
def h(): return {'status':'ok','node':'AiMetaverse-Orgin'}
