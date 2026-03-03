from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    roc_auc_score
)

def evaluate_classification(model,X_test,y_test):
    y_pred=model.predict(X_test)
    y_prob=model.predict_proba(X_test)[:,1]

    metrics={
        "confusion_matrix": confusion_matrix(y_test,y_pred),
        "classification_report": classification_report(y_test,y_pred,output_dict=True),
        "roc_auc": roc_auc_score(y_test,y_prob)
    }

    return metrics

def print_evaluation(metrics):
    print("Confusion Matrix:")
    print(metrics["confusion_matrix"])

    print("\nClassification Report:")
    report=metrics["classification_report"]
    for label,scores in report.items():
        if isinstance(scores,dict):
            precision=scores.get("precision",0)
            recall=scores.get("recall",0)
            f1=scores.get("f1-score",0)
            print(f"{label:>10} | Precision: {precision:.3f} | Recall: {recall:.3f} | F1-Score: {f1:.3f}")
    
    print(f"\nROC AUC: {metrics['roc_auc']:.3f}")