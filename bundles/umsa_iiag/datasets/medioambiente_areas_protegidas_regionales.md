---
type: "Dataset"
title: "aps_regionales"
description: "Capa vectorial MedioAmbiente:Areas Protegidas Regionales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/metadata.json"
    title: "Metadatos de MedioAmbiente:Areas Protegidas Regionales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aps_regionales"
    alt_label:
      - "MedioAmbiente:Areas Protegidas Regionales"
      - "geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28800
      sha256: "769c8107892dcd55b2aa32769a2ae5278cb4a0dcc7fe847b5b27daae6a460513"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 57890
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29102
      sha256: "b8be771e4b84d81a3aa8de51b9df0e324fa5aec6212a232c401187255b7a755d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.085662, -21.503062, -62.454517, -13.583175]
---

# aps_regionales

Capa vectorial MedioAmbiente:Areas Protegidas Regionales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `MedioAmbiente:Areas Protegidas Regionales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales`](https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-68.085662, -21.503062, -62.454517, -13.583175]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_regionales`).
[^metadata]: Metadatos de MedioAmbiente:Areas Protegidas Regionales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_regionales/datapackage.json`).
