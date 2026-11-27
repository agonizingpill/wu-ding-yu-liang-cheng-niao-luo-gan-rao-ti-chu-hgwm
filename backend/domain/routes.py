from domain.roof_gauges_api import router as roof_gauges
from domain.weight_windows_api import router as weight_windows
from domain.artifact_flags_api import router as artifact_flags
from domain.rain_series_api import router as rain_series
from domain.blind_labels_api import router as blind_labels
from domain.model_candidates_api import router as model_candidates
from domain.model_trials_api import router as model_trials
from domain.model_changeovers_api import router as model_changeovers

routers = (roof_gauges, weight_windows, artifact_flags, rain_series,
           blind_labels, model_candidates, model_trials, model_changeovers,)
