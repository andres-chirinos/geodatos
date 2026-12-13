---
type: "Dataset"
title: "CCTT_Grid_Exten"
description: "Capa vectorial geonode:CCTT_Grid_Exten de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/metadata.json"
    title: "Metadatos de geonode:CCTT_Grid_Exten en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CCTT_Grid_Exten"
    alt_label:
      - "geonode:CCTT_Grid_Exten"
      - "geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 392645
      sha256: "0160ded6aab51b34e29d2f4af1c390e70124dfeba2346e16eba8e0b12a65b320"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2163797
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 162767
      sha256: "6250fafdbc60c38a77b9e40f6fbc822fb4cadeec7bcf2ba122f3954a7fad3bd9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.598164, -22.850404, -57.728201, -10.424847]
---

# CCTT_Grid_Exten

Capa vectorial geonode:CCTT_Grid_Exten de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:CCTT_Grid_Exten`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8767
- **Extensión WGS84:** `[-69.598164, -22.850404, -57.728201, -10.424847]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_cctt_grid_exten`).
[^metadata]: Metadatos de geonode:CCTT_Grid_Exten en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_cctt_grid_exten/datapackage.json`).
