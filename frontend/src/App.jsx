import "./App.css";

function App() {
  return (
    <div className="app">
      <header className="header">
        <h1>AI-First CRM - HCP Module</h1>
        <p>Log Healthcare Professional Interactions</p>
      </header>

      <div className="container">
        {/* Left Section */}
        <div className="form-section">
          <h2>Log Interaction</h2>

          <input type="text" placeholder="Doctor Name" />
          <input type="text" placeholder="Hospital" />
          <input type="text" placeholder="Speciality" />
          <input type="date" />

          <input type="text" placeholder="Products Discussed" />

          <textarea
            rows="6"
            placeholder="Meeting Notes"
          ></textarea>

          <button>Save Interaction</button>
        </div>

        {/* Right Section */}
        <div className="chat-section">
          <h2>AI Assistant</h2>

          <div className="chat-box">
            <p><strong>You:</strong> Met Dr. Thomas today...</p>

            <p>
              <strong>AI:</strong> I have summarized your interaction and I'm
              ready to log it.
            </p>
          </div>

          <input
            type="text"
            placeholder="Type your interaction..."
          />

          <button>Ask AI</button>
        </div>
      </div>
    </div>
  );
}

export default App;