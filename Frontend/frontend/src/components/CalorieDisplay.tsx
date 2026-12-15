type CalorieDisplayProps = {
    caloriesToday: number;
    dailyGoal: number;
};

const CalorieDisplay = ({ caloriesToday, dailyGoal }: CalorieDisplayProps) => {
    return (
        <div>
            <h3>Calories today: {caloriesToday}</h3>
            <h3>Goal: {dailyGoal}</h3>
        </div>
    );
};

export default CalorieDisplay;