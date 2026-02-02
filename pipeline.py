from train import train_models
from evaluation import eval,load_refistry,update_registry

def pipeline():
    model_path,X_test,y_test = train_models()
    new_f1 = eval(model_path,X_test,y_test)
    registry = load_refistry()
    old_f1 = registry['f1_score']

    if new_f1 > old_f1:
        update_registry(model_path,new_f1)
    else:
        print("Model is not updated")

if __name__ == '__main__':
    pipeline()