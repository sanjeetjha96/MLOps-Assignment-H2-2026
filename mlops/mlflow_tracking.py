import mlflow

def log_experiment(log, decision):
    with mlflow.start_run():
        mlflow.log_param("log", log)
        mlflow.log_param("decision", decision["action"])
