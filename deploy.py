import os
import requests
from flask import Flask, flash, request, redirect, url_for, render_template, session
from werkzeug.utils import secure_filename

UPLOAD_FOLDER = './static/captionimage'
ALLOWED_EXTENSIONS = ['png', 'jpg', 'jpeg']

app = Flask(__name__, template_folder='template')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = "m4xpl0it"

@app.route('/empty_page')
def empty_page():
    filename = session.get('filename', None)
    os.remove(os.path.join(UPLOAD_FOLDER, filename))
    return redirect(url_for('index'))

@app.route('/image')
def image():
    return render_template("image.html")

@app.route('/text')
def text():
    return render_template("text.html",msg="")

@app.route('/texttoimage',methods=['GET'])
def texttoimage():
    fname=request.args["fname"]
    fn=fname
    print(fname)
    fname="abc/"+fname
    print(fname)
    import os

    all_entries = os.listdir("static/dataset")

    files = [entry for entry in all_entries if not os.path.isdir(entry)]

    print('Files:', files)


    #for x in files:

    path="static/dataset/"+files[0]
    dir_list = os.listdir(path)
    print("Files and directories in '", path, "' :")
    # prints all files
    for f in dir_list:
      x=f.split(".")
      if x[0]==fn:
          fname=f
          break
    fname="abc/"+fname
    return render_template("text.html",msg=fname)


@app.route('/pred_page')
def pred_page():
    pred = session.get('pred_label', None)
    f_name = session.get('filename', None)
    return render_template('pred.html', pred=pred, f_name=f_name)

@app.route('/', methods=['POST', 'GET'])
def index():
    return render_template('index.html')
@app.route('/prediction', methods=['POST', 'GET'])
def prediction():
    try:
        if request.method == 'POST':
            f = request.files['bt_image']
            filename = str(f.filename)

            if filename!='':
                ext = filename.split(".")
                
                if ext[1] in ALLOWED_EXTENSIONS:
                    filename = secure_filename(f.filename)

                    f.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

                    with open(os.path.join(app.config['UPLOAD_FOLDER'], filename),'rb') as img:
                        predicted = requests.post("http://localhost:5000/predict", files={"file": img}).json()

                    session['pred_label'] = predicted['class_name']
                    session['filename'] = filename

                    return redirect(url_for('pred_page'))

    except Exception as e:
        print("Exception\n")
        print(e, '\n')

    return render_template('index.html')

if __name__=="__main__":
    app.run(port=3000,debug=True)
    
