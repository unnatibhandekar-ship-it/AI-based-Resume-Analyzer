document.addEventListener("DOMContentLoaded", function () {

    const fileInput = document.getElementById("resume");

    const fileName = document.getElementById("fileName");

    const jobDescription =
        document.getElementById("job_description");

    const charCount =
        document.getElementById("charCount");

    const form =
        document.getElementById("resumeForm");

    const analyzeButton =
        document.getElementById("analyzeButton");

    const buttonText =
        document.getElementById("buttonText");

    const loadingText =
        document.getElementById("loadingText");


    /* =========================
       FILE SELECTION
    ========================= */

    if (fileInput) {

        fileInput.addEventListener(
            "change",
            function () {

                if (this.files.length > 0) {

                    const file = this.files[0];

                    fileName.textContent =
                        "✓ Selected: " + file.name;

                } else {

                    fileName.textContent = "";

                }

            }
        );

    }


    /* =========================
       CHARACTER COUNTER
    ========================= */

    if (jobDescription) {

        jobDescription.addEventListener(
            "input",
            function () {

                charCount.textContent =
                    this.value.length;

            }
        );

    }


    /* =========================
       FORM SUBMISSION
    ========================= */

    if (form) {

        form.addEventListener(
            "submit",
            function () {

                analyzeButton.disabled = true;

                buttonText.style.display = "none";

                loadingText.style.display =
                    "inline";

            }
        );

    }

});