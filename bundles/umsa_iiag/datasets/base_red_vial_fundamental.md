---
type: "Dataset"
title: "Red_Vial_Fundamental"
description: "Capa vectorial base:Red_Vial_Fundamental de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_base_red_vial_fundamental"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_base_red_vial_fundamental)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/metadata.json"
    title: "Metadatos de base:Red_Vial_Fundamental en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red_Vial_Fundamental"
    alt_label:
      - "base:Red_Vial_Fundamental"
      - "geodatosbolivia_umsa_iiag_base_red_vial_fundamental"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_red_vial_fundamental/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13453681
      sha256: "3acbc4f3f0f47ad84841a2b5d65569e83486d2a009c2fcd13ba1979aea56d73f"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_red_vial_fundamental/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29914224
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_red_vial_fundamental/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 677819
      sha256: "ef410a86ea1a45e48593bfc852ddfe10ff3dbc705d3ca75bb0387e8d3f9a1109"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.594858, -22.735425, -57.707988, -10.808227]
---

# Red_Vial_Fundamental

Capa vectorial base:Red_Vial_Fundamental de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `base:Red_Vial_Fundamental`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_base_red_vial_fundamental`](https://archive.org/details/geodatosbolivia_umsa_iiag_base_red_vial_fundamental)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 368
- **Extensión WGS84:** `[-69.594858, -22.735425, -57.707988, -10.808227]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_base_red_vial_fundamental) (`https://archive.org/details/geodatosbolivia_umsa_iiag_base_red_vial_fundamental`).
[^metadata]: Metadatos de base:Red_Vial_Fundamental en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_red_vial_fundamental/datapackage.json`).
