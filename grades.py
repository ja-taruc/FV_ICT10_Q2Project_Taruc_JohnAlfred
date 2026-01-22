from pyscript import document, display

def general_weighted_average(event=None):
    try:
        # Student info
        fname = document.getElementById("fname").value
        lname = document.getElementById("lname").value
        glevel = document.getElementById("glevel").value

        # Grades
        science = float(document.getElementById("sci").value or 0)
        english = float(document.getElementById("eng").value or 0)
        ict = float(document.getElementById("ict").value or 0)
        math = float(document.getElementById("math").value or 0)
        filipino = float(document.getElementById("filo").value or 0)
        pe = float(document.getElementById("pe").value or 0)

        # Weighted computation
        weighted_sum = (
            science * 5 +
            math * 5 +
            english * 5 +
            filipino * 3 +
            ict * 2 +
            pe * 1
        )

        total_units = 5 + 5 + 5 + 3 + 2 + 1
        gwa = weighted_sum / total_units

        # Summary
        summary = f"""
        Science : {science}
        Math    : {math}
        English : {english}
        Filipino: {filipino}
        ICT     : {ict}
        PE      : {pe}
        """

        # Display output
        document.getElementById("result").innerHTML = f"<b>Name:</b> {fname} {lname}<br><b>Grade Level:</b> {glevel}"

        # Detailed summary and GWA
        document.getElementById("status").innerHTML = f"<pre>{summary}</pre><h3>GWA: {gwa:.2f}</h3>"
    except Exception as e:
        display(f"Error: {str(e)}", target="result")