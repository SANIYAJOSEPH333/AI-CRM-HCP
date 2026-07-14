import { useState, useEffect } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [doctorName, setDoctorName] = useState("");
  const [hospital, setHospital] = useState("");
  const [speciality, setSpeciality] = useState("");
  const [interactionDate, setInteractionDate] = useState("");
  const [productsDiscussed, setProductsDiscussed] = useState("");
  const [meetingNotes, setMeetingNotes] = useState("");

  const [interactions, setInteractions] = useState([]);
  const [query, setQuery] = useState("");
  const [aiResponse, setAiResponse] = useState("");

  const fetchInteractions = async () => {
    try {
      const response = await axios.get(
        "http://127.0.0.1:8000/interaction/all"
      );
      setInteractions(response.data);
    } catch (error) {
      console.error(error);
    }
  };

  const saveInteraction = async () => {
    try {
      await axios.post("http://127.0.0.1:8000/interaction/log", {
        doctor_name: doctorName,
        hospital: hospital,
        speciality: speciality,
        interaction_date: interactionDate,
        products_discussed: productsDiscussed,
        meeting_notes: meetingNotes,
      });

      alert("Interaction Saved Successfully!");

      setDoctorName("");
      setHospital("");
      setSpeciality("");
      setInteractionDate("");
      setProductsDiscussed("");
      setMeetingNotes("");

      fetchInteractions();
    } catch (error) {
      console.error(error);
      alert("Failed to save interaction!");
    }
  };

  const askAI = async () => {
    console.log("Current Query:", query);

    if (!query.trim()) {
      alert("Please enter a question.");
      return;
    }

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/ai/chat",
        {
          query: query,
        }
      );

      setAiResponse(response.data.response);
    } catch (error) {
      console.error(error);
      alert("Failed to get AI response!");
    }
  };

  useEffect(() => {
    fetchInteractions();
  }, []);

  return (
    <div className="app">
      <header className="header">
        <h1>AI-First CRM - HCP Module</h1>
        <p>Log Healthcare Professional Interactions</p>
      </header>

      <div className="container">
        <div className="form-section">
          <h2>Log Interaction</h2>

          <input
            type="text"
            placeholder="Doctor Name"
            value={doctorName}
            onChange={(e) => setDoctorName(e.target.value)}
          />

          <input
            type="text"
            placeholder="Hospital"
            value={hospital}
            onChange={(e) => setHospital(e.target.value)}
          />

          <input
            type="text"
            placeholder="Speciality"
            value={speciality}
            onChange={(e) => setSpeciality(e.target.value)}
          />

          <input
            type="date"
            value={interactionDate}
            onChange={(e) => setInteractionDate(e.target.value)}
          />

          <input
            type="text"
            placeholder="Products Discussed"
            value={productsDiscussed}
            onChange={(e) => setProductsDiscussed(e.target.value)}
          />

          <textarea
            rows="6"
            placeholder="Meeting Notes"
            value={meetingNotes}
            onChange={(e) => setMeetingNotes(e.target.value)}
          />

          <button onClick={saveInteraction}>
            Save Interaction
          </button>
        </div>

        <div className="chat-section">
          <h2>AI Assistant</h2>

          <div className="chat-box">
            <p><strong>Current Query:</strong> {query}</p>

            {aiResponse && (
              <p>
                <strong>AI:</strong> {aiResponse}
              </p>
            )}
          </div>

          <input
            type="text"
            placeholder="Ask AI..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
          />

          <button onClick={askAI}>
            Ask AI
          </button>
        </div>
      </div>

      <div className="interaction-list">
        <h2>Saved Interactions</h2>

        {interactions.map((item) => (
          <div key={item.id} className="interaction-card">
            <h3>{item.doctor_name}</h3>
            <p><strong>Hospital:</strong> {item.hospital}</p>
            <p><strong>Speciality:</strong> {item.speciality}</p>
            <p><strong>Date:</strong> {item.interaction_date}</p>
            <p><strong>Products:</strong> {item.products_discussed}</p>
            <p><strong>Notes:</strong> {item.meeting_notes}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

export default App;