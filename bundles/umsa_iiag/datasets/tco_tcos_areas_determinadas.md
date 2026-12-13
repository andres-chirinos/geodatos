---
type: "Dataset"
title: "TCOs_Areas_Determinadas"
description: "Capa vectorial TCO:TCOs_Areas_Determinadas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/metadata.json"
    title: "Metadatos de TCO:TCOs_Areas_Determinadas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "TCOs_Areas_Determinadas"
    alt_label:
      - "TCO:TCOs_Areas_Determinadas"
      - "geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3958131
      sha256: "18f20d4d371fbbbcb890e33c591a192249be99b512093d2877c21d7bca987e3b"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9326647
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 457085
      sha256: "849850b60498fc330e2194b44d29aa1482c5b1cda283973de63d77412fc38bd8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567822, -22.906669, -57.676338, -10.900933]
---

# TCOs_Areas_Determinadas

Capa vectorial TCO:TCOs_Areas_Determinadas de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `TCO:TCOs_Areas_Determinadas`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas`](https://archive.org/details/geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 245
- **Extensión WGS84:** `[-69.567822, -22.906669, -57.676338, -10.900933]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas) (`https://archive.org/details/geodatosbolivia_umsa_iiag_tco_tcos_areas_determinadas`).
[^metadata]: Metadatos de TCO:TCOs_Areas_Determinadas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/tco_tcos_areas_determinadas/datapackage.json`).
