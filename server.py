from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse


app = FastAPI()

hit_count = 0


PROFILES = [
    {
        "name": "Priya",
        "role": "Software Developer",
        "skills": ["Python", "FastAPI", "React"],
        "company": "Google",
        "location": "Chennai, India",
    },
    {
        "name": "Arjun",
        "role": "AI Engineer",
        "skills": ["Machine Learning", "Python"],
        "company": "Microsoft",
        "location": "Bangalore, India",
    },
    {
        "name": "Meera",
        "role": "UI/UX Designer",
        "skills": ["Figma", "Design"],
        "company": "Adobe",
        "location": "Mumbai, India",
    },
    {
        "name": "Rahul",
        "role": "Full Stack Developer",
        "skills": ["JavaScript", "Node.js"],
        "company": "Amazon",
        "location": "Hyderabad, India",
    },
]


HTML_PAGE = """
<!doctype html>
<html>

<head>

<title>LinkedIn Profiles</title>

<style>

body {
    font-family: Arial, sans-serif;
    background:#f3f2ef;
    max-width:1000px;
    margin:auto;
    padding:20px;
}


h1 {
    color:#0a66c2;
}


.visitor {
    color:gray;
    margin-bottom:20px;
}


.grid {

    display:grid;

    grid-template-columns:
    repeat(auto-fill,minmax(250px,1fr));

    gap:20px;
}


.card {

    background:white;

    padding:20px;

    border-radius:12px;

    box-shadow:0 2px 8px #ccc;
}


.profile {

    width:70px;

    height:70px;

    background:#0a66c2;

    color:white;

    border-radius:50%;

    display:flex;

    justify-content:center;

    align-items:center;

    font-size:30px;
}


.role {

    color:#555;

    font-weight:bold;
}


.skills {

    color:#0a66c2;
}

</style>

</head>


<body>


<h1>💼 LinkedIn Network</h1>


<div class="visitor">

Profile visitor #__COUNT__

</div>


<div id="grid" class="grid"></div>



<script>


fetch('/profiles')

.then(response => response.json())

.then(data => {


const grid =
document.getElementById('grid');


for(const person of data.profiles){


const card =
document.createElement('div');


card.className="card";


card.innerHTML = `


<div class="profile">

${person.name[0]}

</div>


<h2>${person.name}</h2>


<div class="role">

${person.role}

</div>


<p>
🏢 ${person.company}
</p>


<p>
📍 ${person.location}
</p>


<p class="skills">

${person.skills.join(" • ")}

</p>

`;


grid.appendChild(card);

}

});


</script>


</body>

</html>
"""



@app.get("/profiles")
async def get_profiles(request: Request):

    client_ip = (
        request.client.host
        if request.client
        else "unknown"
    )


    print(
        f"[{hit_count}] {client_ip} -> /profiles",
        flush=True
    )


    return {
        "profiles": PROFILES
    }



@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    global hit_count

    hit_count += 1


    client_ip = (
        request.client.host
        if request.client
        else "unknown"
    )


    print(
        f"[{hit_count}] {client_ip} -> /",
        flush=True
    )


    return HTMLResponse(
        HTML_PAGE.replace(
            "__COUNT__",
            str(hit_count)
        )
    )