---
type: "Dataset"
title: "Reservas_Forestales"
description: "Capa vectorial Foresstal:Reservas Forestales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_foresstal_reservas_forestales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_foresstal_reservas_forestales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/metadata.json"
    title: "Metadatos de Foresstal:Reservas Forestales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reservas_Forestales"
    alt_label:
      - "Foresstal:Reservas Forestales"
      - "geodatosbolivia_umsa_iiag_foresstal_reservas_forestales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_foresstal_reservas_forestales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 342944
      sha256: "2c96d95c5aa61b49bc5d45b3dff32478c8804d9620ab0c643a07224e985e291f"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_foresstal_reservas_forestales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 732917
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_foresstal_reservas_forestales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80575
      sha256: "e3976ac42a75a9bd774701fbe9116a0e45e3afd3b6a919b198c4600d4ab182ff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.067451, -22.630181, -60.639638, -11.851743]
---

# Reservas_Forestales

Capa vectorial Foresstal:Reservas Forestales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Foresstal:Reservas Forestales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_foresstal_reservas_forestales`](https://archive.org/details/geodatosbolivia_umsa_iiag_foresstal_reservas_forestales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 41
- **Extensión WGS84:** `[-69.067451, -22.630181, -60.639638, -11.851743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_foresstal_reservas_forestales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_foresstal_reservas_forestales`).
[^metadata]: Metadatos de Foresstal:Reservas Forestales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/foresstal_reservas_forestales/datapackage.json`).
