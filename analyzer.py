<script>
function analyzeSkills() {

    // Mode check
    const mode = document.querySelector('input[name="mode"]:checked').value;

    const role = document.getElementById("role").value;
    if (!role) {
        alert("Please select a job role");
        return;
    }

    /* ===============================
       MODE 1: ANALYZE MY SKILLS
    =============================== */
    if (mode === "analyze") {

        // Collect selected skills
        const checkedSkills = document.querySelectorAll('input[name="skill"]:checked');
        let skills = [];
        checkedSkills.forEach(s => skills.push(s.value));

        // Optional description
        const text = document.getElementById("resumeText").value || "";

        const formData = new FormData();
        formData.append("role", role);
        formData.append("skills", JSON.stringify(skills));
        formData.append("text", text);

        fetch("/analyze", {
            method: "POST",
            body: formData
        })
        .then(res => res.json())
        .then(data => {

            // Show correct section
            document.getElementById("result").classList.remove("hidden");
            document.getElementById("roleResult").classList.add("hidden");

            // Score
            document.getElementById("score").innerText = data.match_score + "%";

            // Missing skills (ONLY ONE LIST)
            const list = document.getElementById("missing");
            list.innerHTML = "";

            if (data.missing_skills.length === 0) {
                list.innerHTML = "<li>No missing skills 🎉</li>";
            } else {
                data.missing_skills.forEach(skill => {
                    list.innerHTML += `<li>${skill}</li>`;
                });
            }

            document.getElementById("result")
                .scrollIntoView({ behavior: "smooth" });
        })
        .catch(err => {
            console.error(err);
            alert("Analysis failed");
        });
    }

    /* ===============================
       MODE 2: VIEW SKILLS FOR ROLE
    =============================== */
    else {

        fetch("/role-skills", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ role: role })
        })
        .then(res => res.json())
        .then(data => {

            // Hide analyze section
            document.getElementById("result").classList.add("hidden");
            document.getElementById("roleResult").classList.remove("hidden");

            // Clear lists
            document.getElementById("coreSkills").innerHTML = "";
            document.getElementById("optionalSkills").innerHTML = "";

            // Core skills
            data.core.forEach(skill => {
                document.getElementById("coreSkills")
                    .innerHTML += `<li>${skill}</li>`;
            });

            // Optional skills
            data.optional.forEach(skill => {
                document.getElementById("optionalSkills")
                    .innerHTML += `<li>${skill}</li>`;
            });

            document.getElementById("roleResult")
                .scrollIntoView({ behavior: "smooth" });
        });
    }
}
</script>
