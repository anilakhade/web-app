import { useEffect, useState } from "react";

function App() {
  const [authenticated, setAuthenticated] = useState(false);
  const [requestToken, setRequestToken] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/zerodha/status/")
      .then((res) => res.json())
      .then((data) => setAuthenticated(data.authenticated));
  }, []);

  const openLogin = async () => {
    const res = await fetch("http://127.0.0.1:8000/api/zerodha/login-url/");
    const data = await res.json();
    window.open(data.login_url, "_blank");
  };

  const saveToken = async () => {
    await fetch("http://127.0.0.1:8000/api/zerodha/token/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ request_token: requestToken }),
    });

    setAuthenticated(true);
  };

  if (authenticated) {
    return (
      <div style={{ padding: "20px" }}>
        <h1>✅ Zerodha Connected</h1>
      </div>
    );
  }

  return (
    <div style={{ padding: "20px" }}>
      <h1>Zerodha Login</h1>

      <button onClick={openLogin}>
        Login to Zerodha
      </button>

      <div style={{ marginTop: "20px" }}>
        <input
          type="text"
          placeholder="Paste request_token here"
          value={requestToken}
          onChange={(e) => setRequestToken(e.target.value)}
        />
      </div>

      <div style={{ marginTop: "10px" }}>
        <button onClick={saveToken}>
          Save
        </button>
      </div>
    </div>
  );
}

export default App;
