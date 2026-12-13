---
type: "Dataset"
title: "vegetacion"
description: "Capa vectorial vegetacion:Mapa de Vegetacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/metadata.json"
    title: "Metadatos de vegetacion:Mapa de Vegetacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vegetacion"
    alt_label:
      - "vegetacion:Mapa de Vegetacion"
      - "geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8353497
      sha256: "d010838261a0563fa32da533146c847c1b9ff049de4ec5a0c550d6cae0d5bf15"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24398518
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4247211
      sha256: "ea1b2362cfe5679a7fa815c21c2c952959f51498b66a3240d06ec66ab518e859"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# vegetacion

Capa vectorial vegetacion:Mapa de Vegetacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `vegetacion:Mapa de Vegetacion`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion`](https://archive.org/details/geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion) (`https://archive.org/details/geodatosbolivia_umsa_iiag_vegetacion_mapa_de_vegetacion`).
[^metadata]: Metadatos de vegetacion:Mapa de Vegetacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/vegetacion_mapa_de_vegetacion/datapackage.json`).
