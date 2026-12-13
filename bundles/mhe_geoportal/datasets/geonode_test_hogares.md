---
type: "Dataset"
title: "Test_hogares"
description: "Capa vectorial geonode:Test_hogares de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_test_hogares"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_test_hogares)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/metadata.json"
    title: "Metadatos de geonode:Test_hogares en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Test_hogares"
    alt_label:
      - "geonode:Test_hogares"
      - "geodatosbolivia_mhe_geoportal_geonode_test_hogares"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_test_hogares/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1819
      sha256: "0c3f2c3f3a4b9680cee5ba20d817b73f3f9973e8dddcefb6c6fd05218f89aad3"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_test_hogares/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 811
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_test_hogares/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17594
      sha256: "49a13f73b3bc047931b3aa2596a0fe56b6ca9ec0114e94b9abadb9da1b574f7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.985922, -17.847713, -63.215477, -13.751309]
---

# Test_hogares

Capa vectorial geonode:Test_hogares de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Test_hogares`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_test_hogares`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_test_hogares)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.985922, -17.847713, -63.215477, -13.751309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_test_hogares) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_test_hogares`).
[^metadata]: Metadatos de geonode:Test_hogares en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_test_hogares/datapackage.json`).
