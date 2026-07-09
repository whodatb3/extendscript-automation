const textInput = document.getElementById('text-color');
const colorInput = document.getElementById('plate-color');

  textInput.addEventListener('input', function () {
    const val = textInput.value.trim();
   
    const hexRegex = /^#([0-9a-f]{3}|[0-9a-f]{6})$/i;

    if (hexRegex.test(val)) {
      colorInput.value = val;
      return;
    }

    const testDiv = document.createElement('div');
    testDiv.style.color = val;

    if (testDiv.style.color !== '') {
      document.body.appendChild(testDiv);
      const computedColor = getComputedStyle(testDiv).color;
      document.body.removeChild(testDiv);

      // Konversi rgb(x,x,x) ke hex
      const rgb = computedColor.match(/\d+/g);
      if (rgb) {
        const hex = "#" + rgb.map(x => {
          const h = parseInt(x).toString(16);
          return h.length === 1 ? "0" + h : h;
        }).join('');
        colorInput.value = hex;
      }
    }
  });


