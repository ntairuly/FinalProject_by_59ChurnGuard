"""Exercise the real ChurnGuard app and saved pipeline without a server."""

import json
import os
import sys
from importlib.metadata import version
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def html_in(block):
    return "\n".join(element.proto.body for element in block.get("html"))


def check_app():
    os.chdir(ROOT)
    require(sys.version_info[:2] == (3, 14), "Use Python 3.14.")
    for pin in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines():
        package, expected = pin.split("==")
        installed = version(package)
        require(installed == expected, f"Expected {package}=={expected}, found {installed}.")

    from streamlit.testing.v1 import AppTest

    from churn_pipeline import RAW_FEATURES

    metadata = json.loads((ROOT / "artifacts/metadata.json").read_text(encoding="utf-8"))
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30)

    def verify_render():
        for errors in (app.exception, app.error):
            require(not errors, "\n".join(str(error) for error in errors))

    def click(key):
        app.button(key=key).click().run()
        verify_render()

    def submit(expected=None):
        predict = next(button for button in app.button if button.label == "Predict")
        predict.click().run()
        verify_render()
        result = app.session_state["prediction_history"][-1]
        output = html_in(app.tabs[1])
        require("Last submitted prediction" in output, "Missing prediction card.")
        if expected is not None:
            label = {0: "Likely to stay", 1: "Likely to leave"}[result["prediction"]]
            require(label == expected, f"Expected {expected}, observed {label}.")
            require(f"<h2>{expected}</h2>" in output, f"Missing result heading: {expected}.")
        return result["profile"]

    app.run()
    verify_render()
    require(
        [tab.label for tab in app.tabs]
        == ["01 Project Overview", "02 Live Prediction", "03 Model Evaluation"],
        "Expected all three ChurnGuard tabs.",
    )
    overview, _, evaluation = app.tabs
    metrics = metadata["model"]["test"]
    overview_html = html_in(overview)
    for item in ("Test accuracy", "Churn precision", "Churn F1", f"{metrics['accuracy']:.1%}"):
        require(item in overview_html, f"Overview is missing {item}.")
    evaluation_html = html_in(evaluation)
    for item in ("Confusion matrix", "Customer 76", "Wrap-up", "It is a useful screening tool, not a guarantee."):
        require(item in evaluation_html, f"Evaluation is missing {item}.")
    for count in metrics["confusion_matrix"].values():
        require(f">{count}<small>" in evaluation_html, f"Matrix is missing count {count}.")

    inputs = [*app.number_input, *app.selectbox, *app.toggle]
    require(len(inputs) == 12 and {widget.key for widget in inputs} == set(RAW_FEATURES),
            "Expected the 12 raw inputs in the prediction form.")
    click("btn_reset")
    baseline = submit("Likely to stay")
    require(
        (baseline["Subscription Length"], baseline["Frequency of use"], baseline["Complains"]) == (33, 65, 0),
        f"Reset did not restore the demo profile: {baseline}.",
    )
    click("what_if")
    complaint = submit("Likely to leave")
    changed = [key for key in RAW_FEATURES if baseline[key] != complaint[key]]
    require(changed == ["Complains"] and complaint["Complains"] == 1,
            f"Expected only Complains to change; observed {changed}.")
    require("1 of 12 inputs changed" in html_in(app.tabs[1]), "Missing single-input comparison.")
    click("what_if")
    require(submit("Likely to stay") == baseline, "Reversal did not restore the original profile.")

    for preset, label in (("low", "Likely to stay"), ("high", "Likely to leave")):
        click(f"preset_{preset}")
        require(submit(label) == metadata["examples"][preset], f"Wrong values for preset {preset}.")
    click("btn_reset")
    require(not app.session_state["prediction_history"], "Reset did not clear prediction history.")
    output = html_in(app.tabs[1])
    require("Ready for a prediction" in output and "Prediction comparison" not in output,
            "Reset did not clear the previous UI result.")

    app.number_input(key="Frequency of use").set_value(0)
    zero_calls = submit()
    output = html_in(app.tabs[1])
    require(zero_calls["Frequency of use"] == 0 and "0.000 by rule:" in output,
            "The app did not use a zero Failure Rate with zero calls.")
    require("<dt>High Failure</dt>" in output, "Missing High Failure feature details.")


if __name__ == "__main__":
    try:
        check_app()
    except Exception as error:
        print(f"FAIL: {error}", file=sys.stderr)
        sys.exit(1)
    print("PASS: All three tabs, saved model, complaint reversal, both presets, reset and zero calls.")
