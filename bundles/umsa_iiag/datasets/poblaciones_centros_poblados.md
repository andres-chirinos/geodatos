---
type: "Dataset"
title: "centros_poblados"
description: "Capa vectorial Poblaciones:Centros Poblados de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_centros_poblados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_poblaciones_centros_poblados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/metadata.json"
    title: "Metadatos de Poblaciones:Centros Poblados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "centros_poblados"
    alt_label:
      - "Poblaciones:Centros Poblados"
      - "geodatosbolivia_umsa_iiag_poblaciones_centros_poblados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_centros_poblados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2384011
      sha256: "5c31c0f68e146b7938472d8b6a260b35c8f576c3e01356c56f68302d4da3a151"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_centros_poblados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19989932
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_poblaciones_centros_poblados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 657744
      sha256: "0ad27a3ce505e4a0e129a3c0b0076979387e0e7fad8a0fdaaf8782c355488faf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.623521, -22.852493, -57.568792, -9.704484]
---

# centros_poblados

Capa vectorial Poblaciones:Centros Poblados de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Poblaciones:Centros Poblados`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_poblaciones_centros_poblados`](https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_centros_poblados)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28749
- **Extensión WGS84:** `[-69.623521, -22.852493, -57.568792, -9.704484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_poblaciones_centros_poblados) (`https://archive.org/details/geodatosbolivia_umsa_iiag_poblaciones_centros_poblados`).
[^metadata]: Metadatos de Poblaciones:Centros Poblados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/poblaciones_centros_poblados/datapackage.json`).
