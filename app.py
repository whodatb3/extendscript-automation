from flask import Flask, render_template, request, send_from_directory
import subprocess
import os


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TEMPLATES = {
    "1": os.path.join(BASE_DIR, "assets", "template1.aep"),
    "2": os.path.join(BASE_DIR, "assets", "template2.aep"),
    "3": os.path.join(BASE_DIR, "assets", "template3.aep"),
}

app = Flask(__name__)
@app.route('/')
def home():
    return render_template("listpage.html")


@app.route('/template/<template_id>')
def template_form(template_id):
    video_filename = f"template{template_id}.mp4"
    return render_template("vidiodetail.html", template_id=template_id, video_filename=video_filename)

@app.route('/vidiodetail')
def video_detail():
    return render_template("vidioDetail.html")

@app.route('/render', methods=['POST'])
def render_motion():
    text = request.form['text']
    color_hex = request.form['color'].lstrip('#')
    template_id = request.form['template_id']

    r = int(color_hex[0:2], 16) / 255
    g = int(color_hex[2:4], 16) / 255
    b = int(color_hex[4:6], 16) / 255

    output_folder = os.path.abspath("output").replace("\\", "/")
    os.makedirs(output_folder, exist_ok=True)
    output_name = f"{text}.mp4"
    output_path = f"{output_folder}/{output_name}"

    # Ambil path .aep 
    if template_id not in TEMPLATES:
        return "Template tidak ditemukan!", 400

    aep_path = TEMPLATES[template_id].replace("\\", "/")

    if not os.path.exists(aep_path):
        return "File AEP tidak ditemukan!", 404


    jsx_code = f"""
    app.beginUndoGroup("Render From Web");

    var _comp = app.project.item(1);
    _comp.layer("Text Layer").property("Source Text").setValue("{text}");
    _comp.layer("Text Layer 2").property("Source Text").setValue("{text}");
    _comp.layer("Text Layer 3").property("Source Text").setValue("{text}");
    _comp.layer("Text Layer 4").property("Source Text").setValue("{text}");
    _comp.layer("Control Layer").property("Effects").property("Color Control").property("Color").setValue([{r}, {g}, {b}]);

    var rqItem = app.project.renderQueue.items.add(_comp);
    var outputModule = rqItem.outputModule(1);
    outputModule.file = new File("{output_path}");

    app.endUndoGroup();
    app.project.renderQueue.render();
    $.sleep(500);
    app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    app.quit();
    """

    jsx_path = os.path.abspath("render_script.jsx")
    with open(jsx_path, "w") as f:
        f.write(jsx_code)

     # Set path AE disini
    AFTERFX_PATH = r"..."
    subprocess.call([AFTERFX_PATH, aep_path, "-r", jsx_path])

    return render_template("downloadPage.html", filename=output_name)


@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory("output", filename, as_attachment=True)

@app.route('/preview/<filename>')
def preview_file(filename):
    return send_from_directory("output", filename)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
