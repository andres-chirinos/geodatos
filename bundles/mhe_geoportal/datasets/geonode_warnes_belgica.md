---
type: "Dataset"
title: "WARNES_BELGICA"
description: "Capa vectorial geonode:WARNES_BELGICA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_warnes_belgica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_warnes_belgica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/metadata.json"
    title: "Metadatos de geonode:WARNES_BELGICA en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "WARNES_BELGICA"
    alt_label:
      - "geonode:WARNES_BELGICA"
      - "geodatosbolivia_mhe_geoportal_geonode_warnes_belgica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_warnes_belgica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7813
      sha256: "e6f6ecf3d57065b454996275b1927d012299efbfa9ae7f90a62a3697fe971f5f"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_warnes_belgica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24472
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_warnes_belgica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26717
      sha256: "cbe817826ae979fcc197248829ea5c59aa5336b7f6cbd519a7d18705ebc4559c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.275994, -17.573179, -63.147498, -17.526705]
---

# WARNES_BELGICA

Capa vectorial geonode:WARNES_BELGICA de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:WARNES_BELGICA`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_warnes_belgica`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_warnes_belgica)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 69
- **Extensión WGS84:** `[-63.275994, -17.573179, -63.147498, -17.526705]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_warnes_belgica) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_warnes_belgica`).
[^metadata]: Metadatos de geonode:WARNES_BELGICA en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_warnes_belgica/datapackage.json`).
