import { useState } from "react";

import './App.css'
import PhotoCapture from "./components/PhotoCapture";
import LogButton from './components/LogButton';
import CalorieDisplay from "./components/CalorieDisplay";

function App() {
  const [photo, setPhoto] = useState <File | null>(null);
  const [caloriesToday, setCaloriesToday] = useState<number>(0);
  const dailyGoal = 2000;
  const [isAnalysing, setIsAnalysing] = useState(false);

  const handlePhoto = (file: File) => {
    console.log(file.name, file.type, `${Math.round(file.size / 1024)} KB`);
    setPhoto(file);
  };

  const handleClick = async () => {
    if (!photo) return; // nothing selected yet
      setIsAnalysing(true);
    try {

      const formData = new FormData();
    formData.append("image", photo); // "image" is the field name the backend reads

    const res = await fetch("http://localhost:8000/api/meals/analyze", {
      method: "POST",
      body: formData,

    });
    
    if (!res.ok) throw new Error(`Upload failed: ${res.status}`);
    const meal = await res.json();
    console.log(meal);
    setCaloriesToday(prev => prev + meal.total_kcal)
  } finally {
    setIsAnalysing(false);
  }
  }

   return (
    <main>
      <PhotoCapture onPhoto={handlePhoto} />
      {photo && <p>Got {photo.name}</p>}
      <LogButton handleClick={handleClick}></LogButton>
      {isAnalysing && <p>Analysing...</p>}
      <CalorieDisplay caloriesToday={caloriesToday} dailyGoal={dailyGoal}/>

    </main>
  );
};


export default App
