from flask import Flask, render_template
import os
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html", env=os.getenv("APP_ENV","Development"))
@app.route("/health")
def health():
    return {"status":"Running","environment":os.getenv("APP_ENV","Development")}
if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
