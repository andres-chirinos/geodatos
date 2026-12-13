---
type: "Dataset"
title: "ucr_Inundacion_SINSAAT"
description: "Capa vectorial Riesgos:Riesgo de Inundacion - SINSAAT de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/metadata.json"
    title: "Metadatos de Riesgos:Riesgo de Inundacion - SINSAAT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ucr_Inundacion_SINSAAT"
    alt_label:
      - "Riesgos:Riesgo de Inundacion - SINSAAT"
      - "geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 246350
      sha256: "aad017d9d4603f6b88c71c6a5077c692c660c807df66c41a0732932839adf910"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 481905
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 92105
      sha256: "452011d4163c29a4c33fa5f6fd87578a370107446f9ff0e501d6c69f2bf04557"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.377541, -22.880172, -57.883993, -9.669644]
---

# ucr_Inundacion_SINSAAT

Capa vectorial Riesgos:Riesgo de Inundacion - SINSAAT de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Riesgo de Inundacion - SINSAAT`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-69.377541, -22.880172, -57.883993, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_riesgo_de_inundacion_sinsaat`).
[^metadata]: Metadatos de Riesgos:Riesgo de Inundacion - SINSAAT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_riesgo_de_inundacion_sinsaat/datapackage.json`).
