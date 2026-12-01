#!/usr/bin/env python3
"""Run the five experiments with your code (supplied; do not modify).

    python run_experiments.py            # all five
    python run_experiments.py e2 e3      # only some of them

Writes ``results/results.json`` and the plots in ``results/``. The whole run
takes well under a minute on a laptop. The short answers in ``answers.md`` refer
to these outputs.

Each experiment runs on its own. If one fails, the others still run, and the
failed one is marked "failed" in ``results.json`` with its old plots removed, so
no output from an earlier run is mixed in. Every entry records when it was run.
"""
import json
import sys
import traceback
from datetime import datetime
from pathlib import Path

import numpy as np

import control
import dp
import prediction
from rlhw import Constant, ExponentialDecay, make_env
from rlhw.data import load_dataset
from rlhw.drivers import (VisitRecorder, greedy_rollout, policy_evaluation, reachable_pairs,
                          run_prediction)
from rlhw.plotting import plot_paths, plot_prediction_errors, plot_training

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"

CONFIG = dict(
    e1=dict(layout="small", theta=1e-10),
    e2=dict(dataset="episodes_small.json", gamma=0.9, alphas=[0.05, 0.2], min_visits=10),
    e3=dict(layout="ledge", method="q_learning", alpha=0.1, n_episodes=200,
            runs=[dict(label="Q0 = 0, epsilon = 0", q0=0.0, epsilon=0.0),
                  dict(label="Q0 = +1, epsilon = 0", q0=1.0, epsilon=0.0),
                  dict(label="Q0 = 0, epsilon = 0.1", q0=0.0, epsilon=0.1),
                  # the same map with rewards in the style of the book's cliff example:
                  # -1 on every transition (also on reaching the goal), -100 for a pit
                  dict(label="Q0 = 0, epsilon = 0, book-style rewards", q0=0.0, epsilon=0.0,
                       rewards=dict(step_reward=-1.0, goal_reward=-1.0, pit_reward=-100.0))],
            coverage_at=[500, 2000], last_episodes=20, seed=0),
    e4=dict(layout="ledge", q0=1.0, alpha=0.1, epsilon=0.1, n_episodes=1000, seeds=list(range(10))),
    e5=dict(epsilon_start=0.1, epsilon_rate=0.9995),
)


def discounted(raw_returns, lengths, gamma):
    """Discounted return of each episode. Valid here because ``ledge`` gives a reward
    only on the last transition of an episode."""
    return [r * gamma ** (n - 1) for r, n in zip(raw_returns, lengths)]


def experiment_1():
    cfg = CONFIG["e1"]
    env = make_env(cfg["layout"]).unwrapped
    V, sweeps = dp.value_iteration(env.P, env.gamma, cfg["theta"])
    vi_policy = dp.policy_improvement(env.P, V, env.gamma)
    policy, V_pi, improvements, eval_sweeps = dp.policy_iteration(env.P, env.gamma, cfg["theta"])
    n_actions = len(env.P[0])
    # work in one-step backups per state: a value-iteration sweep backs up every action;
    # a policy-evaluation sweep backs up only the policy's action; an improvement step
    # looks at every action once
    vi_backups = int(sweeps) * n_actions
    pi_backups = int(eval_sweeps) + int(improvements) * n_actions
    print("E1  value iteration:", sweeps, "sweeps;  policy iteration:", improvements,
          "improvement steps,", eval_sweeps, "evaluation sweeps")
    print(f"E1  one-step backups per state: value iteration {sweeps} x {n_actions} = {vi_backups}; "
          f"policy iteration {eval_sweeps} + {improvements} x {n_actions} = {pi_backups}")
    print(env.format_values(V))
    print(env.format_policy(policy))
    return dict(config=cfg, gamma=env.gamma, vi_values=V.tolist(), vi_sweeps=int(sweeps),
                vi_policy=[int(a) for a in vi_policy], pi_values=np.asarray(V_pi).tolist(),
                pi_policy=[int(a) for a in policy], pi_improvements=int(improvements),
                pi_evaluation_sweeps=int(eval_sweeps),
                backups_per_state=dict(value_iteration=vi_backups, policy_iteration=pi_backups),
                max_value_difference=float(np.max(np.abs(V - V_pi))))


def experiment_2():
    cfg = CONFIG["e2"]
    layout, policy, episodes = load_dataset(HERE / "data" / cfg["dataset"])
    env = make_env(layout).unwrapped
    true_v, _ = policy_evaluation(env.P, policy, cfg["gamma"], 1e-12)
    # compare on the states the data visit at least `min_visits` times; a state the
    # policy never reaches cannot be learned from these episodes
    visits = np.bincount([t.state for ep in episodes for t in ep], minlength=env.n_states)
    states = [s for s in env.nonterminal_states() if visits[s] >= cfg["min_visits"]]
    curves, final = {}, {}
    for alpha in cfg["alphas"]:
        for method, kernel in (("mc", prediction.mc_update), ("td", prediction.td0_update)):
            label = f"{'MC' if method == 'mc' else 'TD(0)'}, alpha = {alpha}"
            V, errors = run_prediction(episodes, method, kernel, alpha, cfg["gamma"],
                                       env.n_states, true_v, states)
            curves[label], final[label] = errors, np.asarray(V).tolist()
    plot_prediction_errors(curves, OUT / "e2_prediction_errors.png",
                           f"E2: MC and TD(0) on the same episodes\n(error over the {len(states)} "
                           f"states visited at least {cfg['min_visits']} times)")
    for label, errors in curves.items():
        print(f"E2  {label:22s} error after 10 / 100 / {len(errors)} episodes: "
              f"{errors[9]:.3f} / {errors[99]:.3f} / {errors[-1]:.3f}")
    return dict(config=cfg, compared_states=[int(s) for s in states], true_values=true_v.tolist(),
                errors=curves, final_values=final)


def experiment_3():
    cfg = CONFIG["e3"]
    pairs = reachable_pairs(make_env(cfg["layout"]))
    runs = []
    for run in cfg["runs"]:
        rewards = run.get("rewards", {})
        env = VisitRecorder(make_env(cfg["layout"], **rewards))
        base = env.unwrapped
        q0 = control.init_q(base.n_states, base.n_actions, run["q0"], base.terminal_states)
        Q, raw, lengths = control.train(env, cfg["method"], base.gamma, Constant(run["epsilon"]),
                                        Constant(cfg["alpha"]), q0, cfg["n_episodes"], cfg["seed"])
        last = env.episode_outcomes[-cfg["last_episodes"]:]
        result = dict(
            label=run["label"], q0=run["q0"], epsilon=run["epsilon"],
            rewards=dict(step=base.step_reward, goal=base.goal_reward, pit=base.pit_reward),
            transitions=int(env.total_transitions), goal_entries=int(env.goal_entries),
            pit_entries=int(env.pit_entries),
            first_episode_reaching_goal=env.first_goal_episode,
            coverage={str(n): env.coverage(pairs, n) for n in cfg["coverage_at"]},
            last_episodes=dict(count=len(last), goal=last.count("goal"), pit=last.count("pit"),
                               time_limit=last.count("time limit"),
                               mean_length=float(np.mean(lengths[-cfg["last_episodes"]:]))))
        runs.append(result)
        print(f"E3  {run['label']:40s} goal reached in {result['goal_entries']:3d} of "
              f"{cfg['n_episodes']} episodes (first in episode {env.first_goal_episode}); "
              f"coverage after {cfg['coverage_at'][0]} transitions: "
              f"{result['coverage'][str(cfg['coverage_at'][0])]:.2f}; last {len(last)} episodes: "
              f"{last.count('goal')} goal, mean length {result['last_episodes']['mean_length']:.1f}")
    return dict(config=cfg, reachable_pairs=len(pairs), runs=runs)


def control_comparison(tag, title, epsilon_schedule):
    cfg = CONFIG["e4"]
    out, curves_disc, curves_pit, paths = {}, {}, {}, {}
    for method, name in (("sarsa", "SARSA"), ("q_learning", "Q-learning")):
        per_seed, disc_runs, pit_runs = [], [], []
        for seed in cfg["seeds"]:
            env = VisitRecorder(make_env(cfg["layout"]))
            base = env.unwrapped
            q0 = control.init_q(base.n_states, base.n_actions, cfg["q0"], base.terminal_states)
            Q, raw, lengths = control.train(env, method, base.gamma, epsilon_schedule,
                                            Constant(cfg["alpha"]), q0, cfg["n_episodes"], seed)
            disc = discounted(raw, lengths, base.gamma)
            greedy = greedy_rollout(make_env(cfg["layout"]), Q, base.gamma)
            disc_runs.append(disc)
            pit_runs.append([1.0 if r < 0 else 0.0 for r in raw])
            per_seed.append(dict(
                seed=seed, transitions=int(env.total_transitions),
                training_pit_frequency=env.pit_entries / cfg["n_episodes"],
                training_mean_raw_return=float(np.mean(raw)),
                training_mean_discounted_return=float(np.mean(disc)),
                last_100_pit_frequency=float(np.mean(pit_runs[-1][-100:])),
                greedy_reaches_goal=greedy["reached_goal"], greedy_moves=greedy["moves"],
                greedy_raw_return=greedy["raw_return"],
                greedy_discounted_return=greedy["discounted_return"],
                greedy_path=greedy["states"]))
        curves_disc[name], curves_pit[name] = disc_runs, pit_runs
        paths[name] = per_seed[0]["greedy_path"]
        out[method] = dict(per_seed=per_seed)
        moves = [p["greedy_moves"] if p["greedy_reaches_goal"] else None for p in per_seed]
        print(f"{tag.upper()}  {name:11s} pits in the last 100 training episodes: "
              f"{np.mean([p['last_100_pit_frequency'] for p in per_seed]):.2f}; "
              f"greedy path moves per seed: {moves}")
    plot_training(curves_disc, OUT / f"{tag}_training_discounted_return.png",
                  f"{title}: discounted return while learning", "discounted return per episode")
    plot_training(curves_pit, OUT / f"{tag}_training_pit_frequency.png",
                  f"{title}: falls while learning", "fraction of episodes ending in a pit")
    plot_paths(make_env(cfg["layout"]), paths, OUT / f"{tag}_greedy_paths.png",
               f"{title}: greedy paths after training (seed {cfg['seeds'][0]})")
    return out


PLOTS = {
    "e1": [], "e2": ["e2_prediction_errors.png"], "e3": [],
    "e4": [f"e4_{n}.png" for n in ("training_discounted_return", "training_pit_frequency", "greedy_paths")],
    "e5": [f"e5_{n}.png" for n in ("training_discounted_return", "training_pit_frequency", "greedy_paths")],
}


def experiment_4():
    cfg4 = CONFIG["e4"]
    return dict(config=cfg4, **control_comparison(
        "e4", "E4 (constant epsilon)", Constant(cfg4["epsilon"])))


def experiment_5():
    cfg4, cfg5 = CONFIG["e4"], CONFIG["e5"]
    return dict(config=dict(cfg4, **cfg5), **control_comparison(
        "e5", "E5 (decaying epsilon)", ExponentialDecay(cfg5["epsilon_start"], cfg5["epsilon_rate"])))


EXPERIMENTS = dict(e1=experiment_1, e2=experiment_2, e3=experiment_3, e4=experiment_4, e5=experiment_5)


def main(names):
    unknown = [n for n in names if n not in EXPERIMENTS]
    if unknown:
        sys.exit(f"unknown experiment(s) {unknown}; choose from {list(EXPERIMENTS)}")
    OUT.mkdir(exist_ok=True)
    path = OUT / "results.json"
    try:
        results = json.loads(path.read_text()) if path.exists() else {}
    except json.JSONDecodeError:
        results = {}
    failed = []
    for name in names or list(EXPERIMENTS):
        for plot in PLOTS[name]:                       # no plot from an earlier run survives
            (OUT / plot).unlink(missing_ok=True)
        stamp = datetime.now().isoformat(timespec="seconds")
        try:
            results[name] = dict(status="complete", run_at=stamp, **EXPERIMENTS[name]())
        except Exception as error:                     # report it and go on with the others
            failed.append(name)
            results[name] = dict(status="failed", run_at=stamp,
                                 error=f"{type(error).__name__}: {error}")
            print(f"{name.upper()}  FAILED: {type(error).__name__}: {error}")
            traceback.print_exc(limit=-3)
        path.write_text(json.dumps(dict(sorted(results.items())), indent=1))
    print("wrote", path)
    if failed:
        print(f"Failed: {failed}. Fix the code they use, then run: "
              f"python run_experiments.py {' '.join(failed)}")
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
