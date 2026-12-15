type CalorieDisplayProps = {
    caloriesToday: number;
    dailyGoal: number;
};

const CalorieDisplay = ({ caloriesToday }: CalorieDisplayProps) => {
    return (
        <div>
            <h3>Calories today: {caloriesToday}</h3>
        </div>
    );
};

export default CalorieDisplay;