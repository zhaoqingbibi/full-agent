HTML_PAGE = '''
<!DOCTYPE html>
<html>
<head>
    <title>AI Coding Agent</title>
    <style>
        body {
            font-family: Arial;
            padding: 40px;
            background: #f5f5f5;
        }

        textarea {
            width: 100%;
            height: 240px;
            padding: 10px;
        }

        button {
            padding: 12px 20px;
            margin-top: 20px;
            cursor: pointer;
        }

        pre {
            background: white;
            padding: 20px;
            overflow-x: auto;
        }
    </style>
</head>
<body>

<h1>AI Coding Agent</h1>

<textarea id="code">
def add(a,b):
    return a+b
</textarea>

<br>

<button onclick="analyzeCode()">Analyze</button>

<h2>Result</h2>

<pre id="result"></pre>

<script>
async function analyzeCode() {

    const code = document.getElementById("code").value;

    const response = await fetch('/analyze', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ code })
    });

    const data = await response.json();

    document.getElementById("result").textContent =
        JSON.stringify(data, null, 2);
}
</script>

</body>
</html>
'''