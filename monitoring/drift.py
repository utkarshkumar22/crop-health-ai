from evidently.report import Report
from evidently.metric_preset import DataDriftPreset


def run_drift_check(reference_df, current_df):
    report = Report(metrics=[DataDriftPreset()])
    report.run(reference_data=reference_df, current_data=current_df)
    report.save_html("monitoring/data_drift_report.html")
