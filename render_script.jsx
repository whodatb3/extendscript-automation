
    app.beginUndoGroup("Render From Web");

    var _comp = app.project.item(1);
    _comp.layer("Text Layer").property("Source Text").setValue("testing");
    _comp.layer("Text Layer 2").property("Source Text").setValue("testing");
    _comp.layer("Text Layer 3").property("Source Text").setValue("testing");
    _comp.layer("Text Layer 4").property("Source Text").setValue("testing");
    _comp.layer("Control Layer").property("Effects").property("Color Control").property("Color").setValue([0.8941176470588236, 0.3607843137254902, 1.0]);

    var rqItem = app.project.renderQueue.items.add(_comp);
    var outputModule = rqItem.outputModule(1);
    outputModule.file = new File("{output_path}");

    app.endUndoGroup();
    app.project.renderQueue.render();
    $.sleep(500);
    app.project.close(CloseOptions.DO_NOT_SAVE_CHANGES);
    app.quit();
    