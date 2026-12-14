type Props = { handleClick: () => void };

const LogButton = ({ handleClick }: Props) => {
    return <button onClick={handleClick}>LOG</button>;
};


export default LogButton