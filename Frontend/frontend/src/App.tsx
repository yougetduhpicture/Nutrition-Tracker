import { useState } from "react";

import './App.css'
import PhotoCapture from "./components/PhotoCapture";
import LogButton from './components/LogButton'

function App() {
  const [photo, setPhoto] = useState <File | null>(null);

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
    </main>
  );
};


export default App
