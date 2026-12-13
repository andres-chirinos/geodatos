---
type: "Dataset"
title: "UsoActualdelaTierra"
description: "Capa vectorial UsoTierra:Uso Actual de la Tierra de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/metadata.json"
    title: "Metadatos de UsoTierra:Uso Actual de la Tierra en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "UsoActualdelaTierra"
    alt_label:
      - "UsoTierra:Uso Actual de la Tierra"
      - "geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11804762
      sha256: "973f21bbc69e1ea83ca52a8729ab17784cb4ab0a0f321b1aeb00eeb25e65ab00"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34089892
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5347501
      sha256: "f5ee2e8a0d6067319382de52e68347df5a80b510d9a05fef3bd5410885bc65af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.908269, -57.452062, -9.654608]
---

# UsoActualdelaTierra

Capa vectorial UsoTierra:Uso Actual de la Tierra de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `UsoTierra:Uso Actual de la Tierra`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra`](https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 55
- **Extensión WGS84:** `[-69.640508, -22.908269, -57.452062, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra) (`https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_uso_actual_de_la_tierra`).
[^metadata]: Metadatos de UsoTierra:Uso Actual de la Tierra en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_uso_actual_de_la_tierra/datapackage.json`).
