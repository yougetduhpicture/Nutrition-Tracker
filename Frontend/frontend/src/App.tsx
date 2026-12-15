import { useState } from "react";

import './App.css'
import PhotoCapture from "./components/PhotoCapture";
import LogButton from './components/LogButton';
import CalorieDisplay from "./components/CalorieDisplay";

function App() {
  const [photo, setPhoto] = useState <File | null>(null);
  const [caloriesToday, setCaloriesToday] = useState<number>(0);
  const dailyGoal = 2000;

  const handlePhoto = (file: File) => {
    console.log(file.name, file.type, `${Math.round(file.size / 1024)} KB`);
    setPhoto(file);
  };

  const handleClick = () => {

  }

   return (
    <main>
      <PhotoCapture onPhoto={handlePhoto} />
      {photo && <p>Got {photo.name}</p>}
      <LogButton handleClick={handleClick}></LogButton>
      <CalorieDisplay caloriesToday={caloriesToday} dailyGoal={dailyGoal}/>

    </main>
  );
};


export default App
