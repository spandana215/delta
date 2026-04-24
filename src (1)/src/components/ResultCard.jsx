function ResultCard({ result }) {
  const getColor = () => {
    if (result.importance === "HIGH") return "text-red-500";
    if (result.importance === "MEDIUM") return "text-yellow-500";
    return "text-green-500";
  };

  return (
    <div className="mt-6 p-6 rounded-xl bg-white dark:bg-dark-700 shadow-lg slide-up">

      <h3 className="text-xl font-semibold mb-4">
        Detection Result
      </h3>

      <div className="space-y-2 text-left">

        <p>
          <span className="font-medium">Sign:</span> {result.label}
        </p>

        <p>
          <span className="font-medium">Action:</span> {result.action_to_be_taken}
        </p>

        <p>
          <span className="font-medium">Confidence:</span> {result.prediction_confidence}
        </p>

        <p className={getColor()}>
          <span className="font-medium">Importance:</span> {result.importance}
        </p>

      </div>
    </div>
  );
}

export default ResultCard;