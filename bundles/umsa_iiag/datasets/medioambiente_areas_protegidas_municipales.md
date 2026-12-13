---
type: "Dataset"
title: "aps_municipales"
description: "Capa vectorial MedioAmbiente:Areas Protegidas Municipales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/metadata.json"
    title: "Metadatos de MedioAmbiente:Areas Protegidas Municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "aps_municipales"
    alt_label:
      - "MedioAmbiente:Areas Protegidas Municipales"
      - "geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 100031
      sha256: "231443714ee2fbb822f0c0bcb3a566b1b1921d9cfb50a6095319b5375fea5a25"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 258932
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31642
      sha256: "27c845baab77b0b9932d348e2a4ae17c223ee31f09cafcd0cec724eb3be2e8fd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.783125, -20.455687, -59.740255, -13.278437]
---

# aps_municipales

Capa vectorial MedioAmbiente:Areas Protegidas Municipales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `MedioAmbiente:Areas Protegidas Municipales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales`](https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.783125, -20.455687, -59.740255, -13.278437]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_medioambiente_areas_protegidas_municipales`).
[^metadata]: Metadatos de MedioAmbiente:Areas Protegidas Municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/medioambiente_areas_protegidas_municipales/datapackage.json`).
