import json
from pathlib import Path

from rdflib import RDF, URIRef
from rdflib.namespace import DCAT

from stages.fetch import parse_and_canonicalize


def test_official_projection_parses_and_preserves_dcat():
    graph, nt = parse_and_canonicalize(b"<http://identifiers.org/x> a <http://www.w3.org/ns/dcat#Dataset> .")
    assert (URIRef("http://identifiers.org/x"), RDF.type, DCAT.Dataset) in graph
    assert b"http://identifiers.org/x" in nt


def test_contract():
    root = Path(__file__).parents[1]
    assert (root / ".bb/dependencies.txt").read_text().strip() == "identifiers-org-registry-data"
    assert json.loads((root / "health/ontology-policy.json").read_text())["passed"]
