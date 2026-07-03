from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.optimize
from scipy.integrate import odeint


def logistic_ode(variables, t, params):
    cells = variables[0]
    growth_rate, carrying_capacity = params
    return [growth_rate * cells * (1 - cells / carrying_capacity)]


def loss_function(params, timepoints, cell_counts):
    y0 = [cell_counts[0]]
    model_time = np.linspace(timepoints[0], timepoints[-1], num=len(timepoints))
    output = odeint(logistic_ode, y0, model_time, args=(params,))
    residuals = cell_counts - output[:, 0]
    return np.sum(residuals ** 2)


def main(project_root: str | Path = '.') -> None:
    root = Path(project_root)
    data = pd.read_csv(root / 'data' / 'raw' / 'cell_count_data.csv')
    timepoints = data['time'].to_numpy(dtype=float)
    cell_counts = data['cell_count'].to_numpy(dtype=float)

    initial_params = np.array([1.0, max(cell_counts) * 1.2])
    fitted_params = scipy.optimize.fmin(loss_function, initial_params, args=(timepoints, cell_counts), disp=False)

    t = np.linspace(timepoints.min(), timepoints.max(), 500)
    output = odeint(logistic_ode, [cell_counts[0]], t, args=(fitted_params,))

    figures_dir = root / 'reports' / 'figures'
    tables_dir = root / 'reports' / 'tables'
    figures_dir.mkdir(parents=True, exist_ok=True)
    tables_dir.mkdir(parents=True, exist_ok=True)

    pd.DataFrame({
        'parameter': ['growth_rate', 'carrying_capacity'],
        'estimate': fitted_params,
    }).to_csv(tables_dir / 'logistic_growth_parameters.csv', index=False)

    plt.figure(figsize=(8, 5))
    plt.scatter(timepoints, cell_counts, label='Observed data')
    plt.plot(t, output[:, 0], label='Fitted logistic model')
    plt.title('Cell count logistic growth model')
    plt.xlabel('Time')
    plt.ylabel('Cell count')
    plt.legend()
    plt.tight_layout()
    plt.savefig(figures_dir / 'cell_count_logistic_growth_fit.png', dpi=150)
    plt.close()

    print(f'growth_rate={fitted_params[0]:.4f}, carrying_capacity={fitted_params[1]:.4f}')


if __name__ == '__main__':
    main(Path(__file__).resolve().parents[1])
