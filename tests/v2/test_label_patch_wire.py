import json

import responses

from plane.api.v2._kernel.transport import V2Transport
from plane.api.v2.labels import Labels
from plane.models.v2.labels import UpdateLabel


@responses.activate
def test_label_patch_preserves_null_and_zero_without_sending_unset_fields(config):
    route = "https://api.example.com/api/v2/workspaces/acme/projects/project/labels/label/"
    responses.patch(route, json={"id": "label", "parent_id": None, "sort_order": 0})
    label = Labels(V2Transport(config)).update(
        "acme", "project", "label", UpdateLabel(parent_id=None, sort_order=0, external_id=None)
    )
    assert label.parent_id is None
    assert label.sort_order == 0
    assert json.loads(responses.calls[0].request.body) == {
        "parent_id": None,
        "sort_order": 0,
        "external_id": None,
    }
