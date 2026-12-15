import { useEffect, useState } from "react";
import "../css/PhotoCapture.css";

type Props = { onPhoto: (file: File) => void };

const PhotoCapture = ({ onPhoto }: Props) => {
  const [preview, setPreview] = useState<string | null>(null);

  useEffect(() => {
    return () => { if (preview) URL.revokeObjectURL(preview); };
  }, [preview]);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setPreview(URL.createObjectURL(file));
    onPhoto(file);
    e.target.value = "";
  };

  return (
    <div className="photo-capture">
      {preview && <img src={preview} alt="Your meal" className="photo-capture__preview" />}
      <label className="photo-capture__button">
        {preview ? "Retake photo" : "Take a photo of your meal"}
        <input
          type="file"
          accept="image/*"
          capture="environment"
          onChange={handleChange}
          hidden
        />
      </label>
    </div>
  );
};

export default PhotoCapture;