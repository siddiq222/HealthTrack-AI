import pandas as pd
import numpy as np
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.naive_bayes import CategoricalNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import AdaBoostClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report,accuracy_score,f1_score,precision_score,recall_score
from sklearn.metrics import make_scorer, precision_score, recall_score, f1_score
from sklearn.naive_bayes import CategoricalNB
from sklearn.model_selection import GridSearchCV
import warnings
warnings.filterwarnings('ignore')

train=pd.read_csv(r"C:\innomatics\symptomps_task\data\train.csv")
test=pd.read_csv(r"C:\innomatics\symptomps_task\data\test.csv")
X_train=train.drop('condition',axis=1)
y_train=train[['condition']]
X_test=test.drop('condition',axis=1)
y_test=test[['condition']]

skf = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

scoring = {
    'accuracy': 'accuracy',
    'macro_precision': make_scorer(precision_score, average='macro'),
    'macro_recall': make_scorer(recall_score, average='macro'),
    'macro_f1': make_scorer(f1_score, average='macro')
}

def perform_cross_validation(model, X, y):

    cv_results = cross_validate(
        model,
        X,
        y,
        cv=skf,
        scoring=scoring,
        return_train_score=True
    )

    results = {
        'accuracy': cv_results['test_accuracy'].mean(),
        'macro_precision': cv_results['test_macro_precision'].mean(),
        'macro_recall': cv_results['test_macro_recall'].mean(),
        'macro_f1': cv_results['test_macro_f1'].mean(),
        'train_macro_f1': cv_results['train_macro_f1'].mean(),
        'std_macro_f1': cv_results['test_macro_f1'].std()
    }

    return results